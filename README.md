<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/visuals/squarewise-logo.svg">
    <img src="docs/visuals/squarewise-logo.svg" alt="Squarewise Logo" width="480">
  </picture>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-AGPL--3.0--only-blue.svg" alt="License: AGPL-3.0-only"></a>
  <a href="https://kotlinlang.org"><img src="https://img.shields.io/badge/Kotlin-2.4.21-purple.svg" alt="Kotlin"></a>
  <a href="https://spring.io/projects/spring-boot"><img src="https://img.shields.io/badge/Spring%20Boot-4.2.0-brightgreen.svg" alt="Spring Boot"></a>
  <a href="https://adoptium.net"><img src="https://img.shields.io/badge/Java-25-orange.svg" alt="Java"></a>
</p>

A permanently free, privacy-centric expense-sharing platform for households, couples, roommates, and travel groups. Squarewise is built as a modular Kotlin/Spring Boot ecosystem with REST domain services, an asynchronous event mesh, a GraphQL BFF, and contract-driven API guarantees.

---

## Table of Contents

- [Overview](#overview)
- [Tech Stack](#tech-stack)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Clone & Environment Doctor](#clone--environment-doctor)
  - [Option A: Running with Docker (Recommended)](#option-a-running-with-docker-recommended)
  - [Option B: Native Development (IDE / Gradle)](#option-b-native-development-ide--gradle)
- [Services & Port Mapping](#services--port-mapping)
- [API & Schema Documentation](#api--schema-documentation)
- [Error Codes](#error-codes)
- [Quality & Verification](#quality--verification)
- [Project Structure](#project-structure)
- [Community & Support](#community--support)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

Squarewise provides a modern alternative to proprietary expense splitters with:
- **Fair Financial Allocations**: Equal splits, exact minor amounts, and percentage allocations (with basis-point rounding guarantees).
- **Passwordless Native Authentication**: The Accounts passwordless slice includes email magic-link/code contracts, a decoupled token-minting SPI (`IdentityProviderPort`), refresh-token family policy, and provider-neutral delivery boundaries. It is implemented and verified with live OIDC, broker/Mailpit, REST, GraphQL, WebSocket, Bruno, and CI evidence.

Squarewise is structured into four focused applications and technical libraries:

```mermaid
flowchart LR
    Client[Web / Mobile UI] -->|GraphQL HTTPS & WS| BFF[BFF Gateway<br/>:28080]
    BFF -->|REST HTTPS| Accounts[Accounts Service<br/>:28081]
    BFF -->|REST HTTPS| ExpenseCore[Expense Core Service<br/>:28082]
    BFF -->|REST HTTPS| Notifications[Notifications Service<br/>:28083]
    ExpenseCore -->|Local TX / Outbox| PG[(PostgreSQL)]
    PG --> OutboxRelay[Outbox Relay]
    OutboxRelay --> RMQ[RabbitMQ]
    RMQ --> Notifications
    RMQ -->|Change Hints| BFF
```

| Application | Port | Description & Responsibilities |
|---|:---:|---|
| **[Accounts](app/accounts)** | `28081` | Identity linkage, user profiles, preferences, and data privacy/export requests. |
| **[Expense Core](app/expense-core)** | `28082` | Groups, memberships, invitations, expense allocation algorithms, balance settlements, sync changelog, and transactional outbox. |
| **[Notifications](app/notifications)** | `28083` | User inboxes, notification delivery, delivery channel preferences, and email dispatch. |
| **[GraphQL BFF](app/bff)** | `28080` | Client-facing backend-for-frontend combining upstream REST services into a unified GraphQL API and real-time WebSocket subscriptions. |

---

## Tech Stack

- **Language & Runtime**: [Kotlin 2.4.21](https://kotlinlang.org/) with JVM 25.
- **Framework**: [Spring Boot 4.2.0](https://spring.io/projects/spring-boot) (Spring Data JPA, Spring Web / WebFlux, Spring GraphQL).
- **Build Tool**: [Gradle 9.9.4 (Kotlin DSL)](https://gradle.org/) with centralized version catalog (`gradle/libs.versions.toml`).
- **Database**: [PostgreSQL 17](https://www.postgresql.org/) with pgJDBC 42.7.15, [Flyway](https://flywaydb.org/) schema migrations and Hibernate validation.
- **Messaging & Events**: [RabbitMQ 4.3](https://www.rabbitmq.com/) with Transactional Outbox pattern.
- **Local Mail Testing**: [Mailpit](https://github.com/axllent/mailpit) for capturing outbound SMTP traffic.
- **Testing & Quality**: JUnit 5, MockMvc, WebTestClient, JaCoCo test coverage, and Spotless 8.12.0 linting.

---

## Getting Started

### Prerequisites

Ensure you have the following installed on your workstation:
- **Java 25** (for example, via [SDKMAN!](https://sdkman.io/): `sdk install java 25-open`)
- **Docker & Docker Compose v2** (e.g. Docker Desktop or OrbStack)
- **Python 3.12+** (for contract validation)
- **Make** (standard on macOS and Linux)

### Clone & Environment Doctor

1. Clone the repository:
   ```sh
   git clone https://github.com/ohbus/squarewise.git
   cd squarewise
   ```

2. Run the environment verification check:
   ```sh
   make doctor
   ```

### Fast Track: 1-Click Devcontainer (No Host Toolchain Setup)

Open in VS Code, Cursor, or JetBrains Gateway with zero local toolchain installation:
```sh
code .   # or cursor .
```
Click **"Reopen in Container"** when prompted. The workspace container supplies Java 25, Python 3.12 (`uv`), Node.js 24 LTS, starts all backing services, and seeds realistic development personas. The host still needs Docker and a compatible IDE. See the [Devcontainer Guide](docs/operations/devcontainer.md).

### Option A: Running with Docker

To start the complete environment (Postgres, RabbitMQ, Redis, Mailpit, Keycloak, and all 4 microservices):

```sh
# Build and start all containers in the foreground
make full-up
```

In a second terminal, check status or follow logs:
```sh
# Check container status
make full-status

# Follow logs across all services
make full-logs
```

To shut down the entire container stack:
```sh
make full-down
```

### Option B: Native Development (IDE / Gradle)

If you prefer running and debugging microservices directly inside IntelliJ IDEA or via Gradle:

1. **Start backing dependencies (Postgres, RabbitMQ, Redis, Mailpit, and Keycloak)**:
   ```sh
   make deps-up
   ```

2. **Run an application natively**:
   - **Via Gradle CLI**:
     ```sh
     SPRING_PROFILES_ACTIVE=local \
     SERVER_PORT=28082 \
     SPRING_DATASOURCE_URL=jdbc:postgresql://localhost:25432/squarewise_expense_core \
     SPRING_DATASOURCE_USERNAME=squarewise \
     SPRING_DATASOURCE_PASSWORD=squarewise-local-only \
     SPRING_RABBITMQ_HOST=localhost \
     SPRING_RABBITMQ_PORT=28672 \
     SPRING_RABBITMQ_USERNAME=squarewise \
     SPRING_RABBITMQ_PASSWORD=squarewise-local-only \
     ./gradlew :app:expense-core:bootRun
     ```
   - **Via IntelliJ IDEA**:
     Checked-in run configurations are available under `.run/`:
     - `Squarewise Accounts`
     - `Squarewise Expense Core`
     - `Squarewise Notifications`
     - `Squarewise BFF`

3. **Stop backing dependencies**:
   ```sh
   make deps-down
   ```

---

## Services & Port Mapping

When the stack is running, services are accessible at:

| Component | Host URL | Description / UI |
|---|---|---|
| **GraphQL BFF** | `http://localhost:28080/graphql` | GraphQL HTTP endpoint and WebSocket subscriptions |
| **Accounts API** | `http://localhost:28081` | REST endpoints under `/accounts/v1/` |
| **Expense Core API** | `http://localhost:28082` | REST endpoints under `/expense-core/v1/` |
| **Notifications API** | `http://localhost:28083` | REST endpoints under `/notifications/v1/` |
| **Mailpit Web UI** | `http://localhost:28025` | Inspect outbound confirmation and notification emails |
| **Keycloak OIDC** | `http://localhost:28090` | Local identity provider |
| **Redis** | `localhost:28379` | Distributed rate-limit state |
| **RabbitMQ Management** | `http://localhost:28673` | Credentials: `squarewise` / `squarewise-local-only` |
| **PostgreSQL Database** | `localhost:25432` | Credentials: `squarewise` / `squarewise-local-only` |

---

## Environment Secrets & Cryptographic Keys

Squarewise uses deterministic local fixture keys for clone-and-run local development. For CI repository secrets and production deployments, generate high-entropy keys with:

```sh
# Generate a complete set of cryptographically secure secrets into an ignored file
make generate-secrets

# Or directly via Python; choose env, export, or json serialization
uv run --frozen --no-build python tools/ops/generate_secrets.py --format env

# Load env-format values into the current shell without printing them
set -a; . infra/local/.env.generated; set +a
```

The generator prints only the output path. The generated file is owner-readable
and owner-writable (`0600`) and is ignored by Git; do not copy its contents into
shell history, logs, or committed configuration.

See the complete matrix and GitHub Actions mapping in [`infra/local/env-secrets-matrix.example`](infra/local/env-secrets-matrix.example) and the [CI Secrets Documentation](docs/operations/ci.md#ci-secrets-and-environment-variables).

---

## API & Schema Documentation

Squarewise enforces a contract-first design. All schema definitions reside under [`contracts/`](contracts/):

- **REST Contracts**:
  - Accounts OpenAPI: [`contracts/rest/accounts.openapi.json`](contracts/rest/accounts.openapi.json)
  - Expense Core OpenAPI: [`contracts/rest/expense-core.openapi.json`](contracts/rest/expense-core.openapi.json)
  - Notifications OpenAPI: [`contracts/rest/notifications.openapi.json`](contracts/rest/notifications.openapi.json)
- **GraphQL Schema**: [`contracts/graphql/`](contracts/graphql/): split SDL files for scalars, roots, domain types, and inputs
- **Event Mesh Envelopes**: [`contracts/events/envelope.schema.json`](contracts/events/envelope.schema.json)
- **RFC 9457 Problem Details**: [`contracts/errors/problem.schema.json`](contracts/errors/problem.schema.json)
- **Central Constants**: All endpoints and headers are centralized in `com.subhrodip.squarewise.ids.ApiEndpoints`.

Repository documentation is indexed in [`docs/README.md`](docs/README.md), with [`AGENTS.md`](AGENTS.md) as the working-agreement root.

---

## Error Codes

Error handling is implemented through one canonical catalog and static runtime
definitions. The detailed rules live in the [six-digit standard](docs/architecture/error-code-standard.md);
the root README keeps only the working map and onboarding path.

| Concern | Current implementation |
|---|---|
| Taxonomy and allocation | [`contracts/errors/domains.yaml`](contracts/errors/domains.yaml) and [`contracts/errors/error-catalog.yaml`](contracts/errors/error-catalog.yaml) define the frozen domain/module namespace and every allocated code. |
| Identity and metadata | [`libs/errors`](libs/errors/src/main/kotlin/com/subhrodip/squarewise/errors/code/) provides `ErrorCode`, layer/category/severity/retry/disclosure metadata, and governed definitions. |
| Runtime catalogs | [`tools/codegen/generate_error_catalogs.py`](tools/codegen/generate_error_catalogs.py) compiles the catalog into static `AccountsErrors`, `ExpenseErrors`, `NotificationErrors`, `BffErrors`, and `PlatformErrors` objects; [`ErrorCatalog`](libs/errors/src/main/kotlin/com/subhrodip/squarewise/errors/catalog/ErrorCatalog.kt) indexes them without runtime YAML parsing or reflection. |
| Exceptions and boundaries | [`libs/errors`](libs/errors/src/main/kotlin/com/subhrodip/squarewise/errors/exceptions/) provides governed exceptions and bounded diagnostics; REST, GraphQL, WebSocket, messaging, and service code preserve catalog identity at their boundaries. |
| Context ownership | The per-context guides under [`docs/architecture/errors/`](docs/architecture/errors/) describe Accounts, Expense Core, Notifications, BFF, and Platform ownership. |

### Existing taxonomy

Codes use `DM-L-C-EE`: domain, module, published layer, remediation category,
and sequence. Domain `1` is Accounts, `2` Expense Core, `3` Notifications,
`4` BFF, and `9` Platform; `5` through `8` are reserved. The layer and category
registries, allocation ranges, lifecycle rules, and privacy rules are maintained
in the [standard](docs/architecture/error-code-standard.md), not inferred from
HTTP status or exception class.

### Introducing a new code

1. Confirm the condition has distinct remediation, disclosure, retry/idempotency,
   transport, side-effect, or ownership semantics; otherwise reuse an existing code.
2. Select the semantic domain/module, layer, and category from the registries,
   then allocate the next unused sequence in the authoritative YAML catalog.
3. Add all required catalog metadata and regenerate the static Kotlin catalogs.
4. Throw the owning catalog definition through a governed exception or typed
   outcome; update affected REST/GraphQL/event contracts, context docs, tests,
   dashboards, and runbooks.
5. Run `uv run python tools/errors/validate_catalog.py`,
   `uv run python tools/codegen/generate_error_catalogs.py`,
   `./gradlew :libs:errors:test`, `uv run python tools/contracts/validate.py`,
   and the affected service tests.

Never derive a code from an HTTP status, exception class, database vendor code,
external tracking identifier, endpoint, region, or runtime counter. Retired identities and names are
never reused.

---

## Quality & Verification

Squarewise maintains rigorous quality gates. Run any of the following targets:

```sh
# Run fast unit tests
make test-unit

# Run full test suite with JaCoCo coverage reports
make coverage

# Validate contract schemas
make contracts

# Run Spotless formatting check and linters
make lint

# Run full CI validation suite (contracts, tests, coverage, packaging)
make check

# Run live multi-service acceptance test against running stack
make acceptance-live
```

---

## Project Structure

```text
squarewise/
├── app/                        # Deployable applications
│   ├── accounts/               # User identity, profile & privacy service
│   ├── bff/                    # GraphQL BFF gateway & WebFlux adapters
│   ├── expense-core/           # Financial ledger, groups & allocation engine
│   ├── notifications/          # Notification inbox & email delivery service
│   └── web/                    # Reserved future UI workspace
├── contracts/                  # Authoritative API, GraphQL & event schemas
│   ├── errors/                 # RFC 9457 Problem Details schema
│   ├── events/                 # RabbitMQ event envelope schemas
│   ├── graphql/                # GraphQL schema declarations
│   └── rest/                   # OpenAPI 3.1 specifications
├── docs/                       # Comprehensive documentation
│   ├── architecture/           # Architecture decisions & boundaries
│   ├── operations/             # Deployment, quickstart & compose topology
│   ├── product/                # MVP requirements & scope specifications
│   ├── quality/                # Programming principles & coding standards
│   └── tasks/                  # Execution planning and verification records
├── infra/                      # Infrastructure as Code & Compose topologies
│   ├── deploy/                 # Production Compose configuration
│   └── local/                  # Local dev Compose topologies
├── libs/                       # Shared technical libraries
│   ├── db/                     # Common JPA / Flyway configurations
│   ├── errors/                 # Global error handler & ProblemDetail support
│   ├── ids/                    # Centralized ApiEndpoints & identifier helpers
│   ├── observability/          # Tracing & metrics
│   ├── security/               # Common security adapters
│   └── test-support/           # Shared testing utilities
├── tools/                      # Validation scripts & CI tooling
├── ACCESSIBILITY.md            # Accessibility goals, limitations & reporting
├── CODE_OF_CONDUCT.md          # Community behavior & enforcement policy
├── CONTRIBUTING.md             # Developer workflow & contribution guide
├── LICENSE                     # AGPL-3.0-only license terms
├── NOTICE                      # First-party copyright and scope notice
├── Makefile                    # One-command developer CLI
├── README.md                   # Project overview and entry point
└── SECURITY.md                 # Private vulnerability reporting policy
```

---

## Community & Support

- Follow the [Code of Conduct](CODE_OF_CONDUCT.md) in all project spaces.
- Read the [Accessibility Statement](ACCESSIBILITY.md) for current priorities,
  known limitations, and barrier reporting.
- Send every security question or suspected vulnerability privately to
  [security@subhrodip.com](mailto:security+squarewise@subhrodip.com) under the [Security
  Policy](SECURITY.md). Never disclose a suspected vulnerability publicly.

---

## Contributing

We welcome contributions! Please read our [**Contributing Guide (CONTRIBUTING.md)**](CONTRIBUTING.md) for detailed instructions on:
- Setting up your local development environment
- Understanding our documentation-first workflow
- Code style, SOLID file separation, and KDoc standards
- Running tests, linter, and contract validation
- Submitting pull requests

---

## License

Squarewise first-party software is licensed under the [GNU Affero General Public License v3.0 only](LICENSE).
See the [licensing and compliance policy](docs/operations/licensing.md) for
third-party notices, contribution rights, historical releases, and network
deployment obligations.
