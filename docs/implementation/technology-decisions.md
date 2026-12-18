# Technology decisions

## Baseline

Use Kotlin on the JVM, Spring Boot, Gradle Kotlin DSL, Spring MVC for stateful
REST services, and WebFlux/Spring GraphQL for the database-free BFF. Version
selection is verified through dependency resolution and centralized in
`gradle/libs.versions.toml`. The current baseline is Java 25, Kotlin 2.5.0,
Spring Boot 4.2.0, Gradle 9.9.4, and Develocity Gradle plugin 4.5.0. The
Develocity version is kept in `gradle.properties` because settings plugins are
resolved before the project version catalog is available. The earlier Java 26 proposal was superseded;
future baseline changes require a separately verified technology decision.

Kotlin 2.5.0 lists full compatibility through Gradle 9.8.1. The repository
verifies the 9.9.4 pairing on Java 25 with locked dependencies and hosted CI.
Gradle's embedded Kotlin DSL is independent of the project Kotlin compiler.
The refresh pins pgJDBC 42.7.15 and Spotless 8.12.0 and keeps Flyway 13.13.0.
See [OPS-34](../tasks/details/OPS-34.md) for the validation record.

## Persistence

Use Spring Data JPA with Hibernate for ordinary aggregate persistence. This
reduces mapping code while retaining transactions, optimistic `@Version`
checks, and fetch planning. Use native SQL only for group-revision locking,
outbox/job claiming and measured specialized queries. Flyway owns one
fresh-install baseline migration per service. This repository intentionally
does not upgrade databases created by the retired multi-version migration
chains; deployments using this baseline must provision empty service
databases or complete an explicitly managed database rebuild/baseline outside
the application rollout. Existing staging volumes still use the checked-in
role/ownership reconciliation command before application credentials rotate.
Disable
Open Session in View, keep entities private, and return DTOs. The BFF has no database.
Read/write separation is CQRS-oriented, not event-sourced: commands and consistency-critical
reads use the writer; explicit query ports may use named read pools under a documented
consistency policy. `libs/db` owns multi-reader instance routing, atomic round-robin
replica load-balancing, writer transaction affinity, route guards, replica health, and
database telemetry via declarative `@DbReader`, `@DbWriter`, and `@DbRouteContext`
annotations and `DbRouteAspect`. See `docs/implementation/cqrs-data-access-plan.md`
and `docs/architecture/cqrs-data-access.md`. Explicitly approved non-strong
reader queries may use bounded writer fallback when replica health or causal
watermark checks reject every reader; commands and strong reads remain
writer-bound. Accounts `GET /me` is an approved reader-bound query.

PostgreSQL is authoritative for money, audit, balances, synchronization and
outbox records. Each service has separate credentials and tables. Databases may
share a cluster initially, but cross-service SQL, foreign keys and entities are
forbidden. Store monetary values as integer minor units internally and strings
on JSON/GraphQL boundaries.

Same-service foreign keys remain the durable referential-integrity guard,
including the writer-intensive tables listed above. Application validators
(`EntityReferenceValidator` in Expense Core and `AccountReferenceValidator` in
Accounts) provide friendly authorization and input errors before persistence;
they do not replace database constraints. The fresh-install baseline retains
same-service constraints and contains no cross-service foreign keys. Any future
constraint change requires a separately reviewed additive migration and
compatibility plan. Hot read paths utilize bounded in-memory
caches (`GroupAccessCache`, `ProfileCache`, `PreferenceCache`) with local cache
evictions synchronized to transaction `afterCommit` to prevent dirty reads on the
same instance. Cross-instance caches remain eventually consistent until invalidation
propagation or TTL expiry; balances and authorization are writer-bound.

## Messaging and API

REST over HTTPS is the synchronous service boundary. RabbitMQ via the
`spring-boot-starter-rabbitmq` Spring AMQP 0.9.1 integration delivers
transactional-outbox events to notifications and BFF invalidation fan-out. The
generic `spring-boot-starter-amqp` starter targets AMQP 1.0 and is not the
correct dependency for this application's `org.springframework.amqp.rabbit.*`
APIs. Use publisher confirms, durable queues, manual acknowledgements,
deduplicating inbox records, bounded retry and parking queues. A socket is only
an invalidation hint; REST snapshot/change-feed recovery remains authoritative.

GraphQL over HTTPS is the current BFF client API. GraphQL subscriptions over
authenticated WebSockets carry group IDs and revisions, never authoritative
balances. Every BFF replica has its own temporary fan-out queue.

The Spring Boot 4.2/RabbitMQ migration and its dependency-release audit are
recorded in [PR #69](https://github.com/ohbus/squarewise/pull/69) and the
stable verification ledger in [`docs/tasks/progress.md`](../tasks/progress.md).

## Security and operations

Production deployments currently use Keycloak as the selected OIDC provider,
with a provider-neutral configuration and Spring Security resource-server
validation in every service. Keycloak is also the optional local OIDC provider
for realistic integration testing. It is an infrastructure choice rather than
a domain dependency: no application code may depend on Keycloak-specific APIs
or claims, so Auth0, Okta, Entra ID, or another OIDC provider can be selected in
future through configuration and an adapter boundary. The existing passthrough
bearer-token principal remains a narrowly scoped local-demo mechanism only; it
accepts no proof of identity and therefore does not constitute production or
OIDC evidence. See
`docs/security/authentication-hardening.md` and task `AUTH-01` for the staged
hardening plan.
Services enforce membership authorization themselves. Use Actuator,
Micrometer and OpenTelemetry-compatible tracing; structured logs exclude money
payloads, invitation secrets and tokens. Docker Compose supports local
PostgreSQL, RabbitMQ, Redis and SMTP capture. Redis is mandatory for ephemeral
distributed rate limiting in local, staging and production; it is not a source of
truth for identity, sessions, audit or financial state. Local single-database
reader mode is diagnostic only and is not replica evidence. Kubernetes, Kafka, JPA
second-level caching, multi-region writes and sharding are deferred until measured
requirements justify them.
Local Compose owns a disposable password-protected Redis instance; staging and
production Compose consume an externally managed Redis endpoint whose host,
credential, port, and TLS mode are required deployment inputs. No application
profile may select PostgreSQL, process-local memory, or an implicit Redis fallback
for rate-limit state.

## Python tooling and environment management

Repository Python scripts, contract verifiers, and operational tools use
`pyproject.toml` with Hatchling as the build backend, exposing `tests` and `tools`
as editable packages. Dependencies and tool versions (including mypy and yamllint)
are pinned in a committed `uv.lock`. `uv` is the authoritative environment and
package manager across local developer workstations and CI workflows (`uv sync --frozen --no-build`
and `uv run --frozen --no-build`). No ephemeral `uvx` executions or manual `PYTHONPATH` exports are
permitted.

## Devcontainer architecture and toolchain baseline

The repository provides a containerized development environment adopting the
official OCI Devcontainer specification and a native Devcontainer Compose
topology (`dockerComposeFile`), avoiding root-equivalent Docker-outside-of-Docker
(DooD) host socket mounting (`/var/run/docker.sock`). The workspace container
operates as an unprivileged service on the shared internal Docker network
`squarewise-local-net`, communicating with PostgreSQL, RabbitMQ, Redis, Mailpit,
and Keycloak via TCP and HTTP.

The Devcontainer workspace image is pinned to Ubuntu 24.04
(`mcr.microsoft.com/devcontainers/base:ubuntu-24.04`), Microsoft OpenJDK 25
(matching CI reusable workflows and the Gradle toolchain baseline), Python 3.12+
managed exclusively by `uv`, and Node.js 24 LTS for executing `@usebruno/cli@4.1.0`
via `npx` during local verification. Direct database interaction uses
`postgresql-client` over standard TCP wire protocol. All central version
definitions are maintained in `infra/versions.env.example` without ad-hoc duplication.

## Deterministic local port allocation and networking model

Local development avoids standard default ports (`5432`, `8080`, `6379`, `5672`, `1025`, `8025`)
and unpredictable ephemeral port bindings in favor of a deterministic, collision-free `28xxx` port
family (`28080`–`28091`, `25432`, `28672`–`28673`, `28379`, `21025`, `28025`). This gives all developers
and automated test harnesses a shared, invariant vocabulary across workstations without risk of
collisions against personal PostgreSQL, Redis, or Keycloak instances running on host machines.

Inside the Docker bridge network (`squarewise-local-net`), containers bind to standard native ports
(`5432`, `5672`, `6379`, `1025`, `8080`) and communicate using descriptive domain hostnames
(`postgres-db`, `message-broker`, `rate-limit-redis`, `mailpit-email`, `idp-keycloak`, `accounts-api`,
`expense-core-api`, `notifications-api`, `squarewise-bff`).

Direct host networking (`network_mode: host`) was evaluated and rejected because it fails on macOS
and Windows (WSL2), where containers bind to the VM's network namespace rather than the host loopback,
breaking IDE and browser access. A user-defined bridge network combined with deterministic port
forwarding and `extra_hosts: ["host.docker.internal:host-gateway"]` provides 100% cross-platform parity
across Linux, macOS, and Windows.

## Unified version centralization and Docker anti-drift design patterns

To eliminate dependency drift and duplicate configuration between Devcontainers, local Docker Compose,
CI workflows, and developer workstations, the repository applies strict enterprise software design patterns:

1. **Single Authoritative Source of Truth**: All non-secret container image tags (`postgres:17`, `rabbitmq:4.3-management`,
   `redis:8.2-alpine`, `mailpit:v1.27`, `keycloak:26.7.4`), base images (`gradle:9.7.1-jdk25`, `eclipse-temurin:25-jre`,
   `node:24.18.0-bookworm-slim`, `python:3.12-slim`), and toolchain runtimes (`PYTHON_VERSION=3.12`, `UV_VERSION=0.6.5`,
   `DEVCONTAINER_JDK_VERSION=25`, `DEVCONTAINER_NODE_VERSION=24`, `MERMAID_CLI_VERSION=11.12.0`) are declared once in
   `infra/versions.env.example`. Local `.env.example` mirrors these exact values, while JVM library dependencies
   remain exclusively in `gradle/libs.versions.toml`.
2. **Parameterized Multi-Stage Dockerfile Pattern**: No Dockerfile in the repository contains un-parameterized,
   hardcoded base image tags. Every build file (`infra/docker/Dockerfile.jvm`, `Dockerfile.fast`, `Dockerfile.dev`,
   `infra/docs/Dockerfile`, `tests/fixtures/invalid_subject_oidc/Dockerfile`, and `.devcontainer/Dockerfile`) defines
   `ARG <IMAGE_VAR>=<default>` before `FROM ${<IMAGE_VAR>}`. This decouples image definitions from concrete versions
   and allows build environments, Compose, and CI pipelines to override or pin versions without modifying Dockerfiles.
3. **Compose Service Reuse Pattern**: Rather than copying service blocks across compose files, Devcontainer topologies
   use Docker Compose v2 `include: - path: ../infra/local/docker-compose.yml`, while local development overlays use
   `extends: {file: docker-compose.yml, service: ...}`. This guarantees that infrastructure services share identical
   healthchecks, environment configurations, and network topologies across all execution modes.
4. **Automated Zero-Drift SBOM Enforcement**: `tools/ops/validate_sbom_baseline.py` (executed via `make sbom-validate`)
   statically verifies:
   - All required version keys exist in `infra/versions.env.example`.
   - `infra/local/.env.example` container image tags match `infra/versions.env.example` exactly with zero drift.
   - `pyproject.toml` Python requirements align with `PYTHON_VERSION`.
   - All Dockerfiles adhere to the parameterized `ARG` base image pattern.
   - All JVM dependencies in `build.gradle.kts` reference `gradle/libs.versions.toml` without hardcoded version strings.

