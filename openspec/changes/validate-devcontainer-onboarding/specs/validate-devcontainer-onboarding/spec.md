## ADDED Requirements

### Requirement: #35 Validate Dev Container onboarding across supported environments

Reviewers SHALL require verified evidence before closing #35.

#### Scenario: Validate Dev Container onboarding across supported environments

- **WHEN** a contributor submits results for #35
- **THEN** all of the following checks pass
  - Image/toolchain, services/seeding, IDE, operating-system, security, and performance checks have independent reports.
  - Every report identifies its commit SHA and environment.
  - Confirmed defects have focused linked issues with reproduction steps.
  - Documentation is reconciled only after test reports complete.
  - Final decision is **Ready**, **Ready with limitations**, or **Not ready**.

### Requirement: #36 Test Dev Container services, readiness, and seed data

Reviewers SHALL require verified evidence before closing #36.

#### Scenario: Test Dev Container services, readiness, and seed data

- **WHEN** a contributor submits results for #36
- **THEN** all of the following checks pass
  - PostgreSQL, RabbitMQ, Redis, Mailpit, and Keycloak become reachable inside the Docker network.
  - First startup seeds the documented personas and sample data.
  - Re-running the seed path does not duplicate data.
  - Restarting the Dev Container is successful and idempotent.
  - PostgreSQL, Keycloak, and seed failures are reported clearly and do not produce a misleading readiness claim.
  - Readiness timeout behavior is tested or reviewed on a slow start.

### Requirement: #37 Test VS Code and Cursor Dev Container onboarding

Reviewers SHALL require verified evidence before closing #37.

#### Scenario: Test VS Code and Cursor Dev Container onboarding

- **WHEN** a contributor submits results for #37
- **THEN** all of the following checks pass
  - Reopen-in-container works from a clean clone.
  - Recommended extensions install or activate correctly.
  - Java 25 and Gradle import are detected without manual SDK setup.
  - Kotlin navigation, terminal commands, tests, Git identity, and optional SSH-agent forwarding work.
  - Forwarded ports are labeled and discoverable.
  - Any editor-specific limitation is documented.

### Requirement: #38 Test Dev Container image and toolchain

Reviewers SHALL require verified evidence before closing #38.

#### Scenario: Test Dev Container image and toolchain

- **WHEN** a contributor submits results for #38
- **THEN** all of the following checks pass
  - Container runs as the unprivileged `vscode` user.
  - Java 25, Python 3.12, `uv`, Node.js 24, npm, `psql`, Git, and Gradle are usable.
  - `updateContentCommand` completes successfully.
  - `PYTHON_VERSION` and `POSTGRES_CLIENT_VERSION` either control the installed versions or are reported as ineffective configuration.
  - Image size, cold build time, and warm rebuild time are recorded.
  - `make doctor` and `make devcontainer-config` results are recorded.

### Requirement: #39 Test JetBrains Gateway and IntelliJ Dev Container onboarding

Reviewers SHALL require verified evidence before closing #39.

#### Scenario: Test JetBrains Gateway and IntelliJ Dev Container onboarding

- **WHEN** a contributor submits results for #39
- **THEN** all of the following checks pass
  - `.devcontainer/devcontainer.json` creates and starts the environment.
  - The remote backend connects as the unprivileged user.
  - Java 25 SDK and Gradle import work without manual path repair.
  - Indexing, Kotlin navigation, tests, run configurations, terminal, Git, and forwarded services work.
  - Initial indexing time and peak observed memory are reported.
  - JetBrains-specific limitations or missing configuration are documented.

### Requirement: #40 Test Dev Container on Linux

Reviewers SHALL require verified evidence before closing #40.

#### Scenario: Test Dev Container on Linux

- **WHEN** a contributor submits results for #40
- **THEN** all of the following checks pass
  - Clean build, first startup, warm reopen, and rebuild complete.
  - UID mapping, bind mounts, file ownership, executable bits, Git, and line endings behave correctly.
  - Host networking and all documented forwarded ports work.
  - Gradle and `uv` cache volumes persist across rebuilds.
  - Distribution, kernel, runtime, IDE, timings, and any workaround are reported.

### Requirement: #41 Test Dev Container on macOS

Reviewers SHALL require verified evidence before closing #41.

#### Scenario: Test Dev Container on macOS

- **WHEN** a contributor submits results for #41
- **THEN** all of the following checks pass
  - Clean build, first startup, warm reopen, and rebuild complete.
  - Bind mounts, file ownership, executable bits, Git, and line endings behave correctly.
  - Host networking and all documented forwarded ports work.
  - Gradle and `uv` cache volumes persist across rebuilds.
  - Runtime, architecture, IDE, timings, and any workaround are reported.

### Requirement: #42 Test Dev Container ports and security boundaries

Reviewers SHALL require verified evidence before closing #42.

#### Scenario: Test Dev Container ports and security boundaries

- **WHEN** a contributor submits results for #42
- **THEN** all of the following checks pass
  - Every documented internal and host endpoint is checked.
  - Port-collision behavior is observed and reported.
  - Development credentials are clearly identified as local-only.
  - The host Docker socket is not mounted.
  - The workspace remains unprivileged and cannot unexpectedly control the host daemon.
  - Startup output and logs do not expose bearer tokens, private keys, personal data, or host-private paths.
  - Security findings use private reporting where disclosure could be harmful.

### Requirement: #43 Measure Dev Container startup performance and cache persistence

Reviewers SHALL require verified evidence before closing #43.

#### Scenario: Measure Dev Container startup performance and cache persistence

- **WHEN** a contributor submits results for #43
- **THEN** all of the following checks pass
  - Record cold image build, first startup, warm reopen, rebuild, Gradle import/build, and `uv sync` timings.
  - Confirm Gradle and `uv` caches persist across container rebuilds.
  - Test whether the documented 4–6 GiB recommendation is sufficient during build, indexing, service startup, and unit tests.
  - Record image size, disk use, peak observed memory, and material repeated downloads.
  - Report only measured bottlenecks with reproducible evidence and focused improvement suggestions.

### Requirement: #44 Test Dev Container on Windows and WSL2

Reviewers SHALL require verified evidence before closing #44.

#### Scenario: Test Dev Container on Windows and WSL2

- **WHEN** a contributor submits results for #44
- **THEN** all of the following checks pass
  - Clean build, first startup, warm reopen, and rebuild complete.
  - Repository placement, bind mounts, file ownership, executable bits, and line endings behave correctly.
  - Host networking and all documented forwarded ports work.
  - Gradle and `uv` cache volumes persist across rebuilds.
  - Windows/WSL versions, IDE, timings, and any workaround are reported.
