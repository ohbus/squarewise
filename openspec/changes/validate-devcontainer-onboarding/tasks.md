## #35 Validate Dev Container onboarding across supported environments

### Dependencies

- Children #36, #37, #38, #39, #40, #41, #42, #43, #44, #45

### Owned paths

- .devcontainer/ (read-only)
- docs/operations/devcontainer.md
- docs/operations/quickstart.md
- README.md

### Acceptance criteria

- [ ] Image/toolchain, services/seeding, IDE, operating-system, security, and performance checks have independent reports.
- [ ] Every report identifies its commit SHA and environment.
- [ ] Confirmed defects have focused linked issues with reproduction steps.
- [ ] Documentation is reconciled only after test reports complete.
- [ ] Final decision is **Ready**, **Ready with limitations**, or **Not ready**.

### Validation commands

- openspec validate validate-devcontainer-onboarding --strict
- git diff --check
- Run each child’s validation commands before closure.

## #36 Test Dev Container services, readiness, and seed data

### Dependencies

- Parent #35

### Owned paths

- GitHub issue report only. Read .devcontainer/ and docs/operations/devcontainer.md without editing shared files.

### Acceptance criteria

- [ ] PostgreSQL, RabbitMQ, Redis, Mailpit, and Keycloak become reachable inside the Docker network.
- [ ] First startup seeds the documented personas and sample data.
- [ ] Re-running the seed path does not duplicate data.
- [ ] Restarting the Dev Container is successful and idempotent.
- [ ] PostgreSQL, Keycloak, and seed failures are reported clearly and do not produce a misleading readiness claim.
- [ ] Readiness timeout behavior is tested or reviewed on a slow start.

### Validation commands

- openspec validate validate-devcontainer-onboarding --strict
- git diff --check
- Verify the checks below against a clean clone.
- `make devcontainer-config` and `make compose-config`

## #37 Test VS Code and Cursor Dev Container onboarding

### Dependencies

- Parent #35

### Owned paths

- GitHub issue report only. Read .devcontainer/ and docs/operations/devcontainer.md without editing shared files.

### Acceptance criteria

- [ ] Reopen-in-container works from a clean clone.
- [ ] Recommended extensions install or activate correctly.
- [ ] Java 25 and Gradle import are detected without manual SDK setup.
- [ ] Kotlin navigation, terminal commands, tests, Git identity, and optional SSH-agent forwarding work.
- [ ] Forwarded ports are labeled and discoverable.
- [ ] Any editor-specific limitation is documented.

### Validation commands

- openspec validate validate-devcontainer-onboarding --strict
- git diff --check
- Verify the checks below against a clean clone.
- `make devcontainer-config` and `make compose-config`

## #38 Test Dev Container image and toolchain

### Dependencies

- Parent #35

### Owned paths

- GitHub issue report only. Read .devcontainer/ and docs/operations/devcontainer.md without editing shared files.

### Acceptance criteria

- [ ] Container runs as the unprivileged `vscode` user.
- [ ] Java 25, Python 3.12, `uv`, Node.js 24, npm, `psql`, Git, and Gradle are usable.
- [ ] `updateContentCommand` completes successfully.
- [ ] `PYTHON_VERSION` and `POSTGRES_CLIENT_VERSION` either control the installed versions or are reported as ineffective configuration.
- [ ] Image size, cold build time, and warm rebuild time are recorded.
- [ ] `make doctor` and `make devcontainer-config` results are recorded.

### Validation commands

- openspec validate validate-devcontainer-onboarding --strict
- git diff --check
- Verify the checks below against a clean clone.
- `make devcontainer-config` and `make compose-config`

## #39 Test JetBrains Gateway and IntelliJ Dev Container onboarding

### Dependencies

- Parent #35

### Owned paths

- GitHub issue report only. Read .devcontainer/ and docs/operations/devcontainer.md without editing shared files.

### Acceptance criteria

- [ ] `.devcontainer/devcontainer.json` creates and starts the environment.
- [ ] The remote backend connects as the unprivileged user.
- [ ] Java 25 SDK and Gradle import work without manual path repair.
- [ ] Indexing, Kotlin navigation, tests, run configurations, terminal, Git, and forwarded services work.
- [ ] Initial indexing time and peak observed memory are reported.
- [ ] JetBrains-specific limitations or missing configuration are documented.

### Validation commands

- openspec validate validate-devcontainer-onboarding --strict
- git diff --check
- Verify the checks below against a clean clone.
- `make devcontainer-config` and `make compose-config`

## #40 Test Dev Container on Linux

### Dependencies

- Parent #35

### Owned paths

- GitHub issue report only. Read .devcontainer/ and docs/operations/devcontainer.md without editing shared files.

### Acceptance criteria

- [ ] Clean build, first startup, warm reopen, and rebuild complete.
- [ ] UID mapping, bind mounts, file ownership, executable bits, Git, and line endings behave correctly.
- [ ] Host networking and all documented forwarded ports work.
- [ ] Gradle and `uv` cache volumes persist across rebuilds.
- [ ] Distribution, kernel, runtime, IDE, timings, and any workaround are reported.

### Validation commands

- openspec validate validate-devcontainer-onboarding --strict
- git diff --check
- Verify the checks below against a clean clone.
- `make devcontainer-config` and `make compose-config`

## #41 Test Dev Container on macOS

### Dependencies

- Parent #35

### Owned paths

- GitHub issue report only. Read .devcontainer/ and docs/operations/devcontainer.md without editing shared files.

### Acceptance criteria

- [ ] Clean build, first startup, warm reopen, and rebuild complete.
- [ ] Bind mounts, file ownership, executable bits, Git, and line endings behave correctly.
- [ ] Host networking and all documented forwarded ports work.
- [ ] Gradle and `uv` cache volumes persist across rebuilds.
- [ ] Runtime, architecture, IDE, timings, and any workaround are reported.

### Validation commands

- openspec validate validate-devcontainer-onboarding --strict
- git diff --check
- Verify the checks below against a clean clone.
- `make devcontainer-config` and `make compose-config`

## #42 Test Dev Container ports and security boundaries

### Dependencies

- Parent #35

### Owned paths

- GitHub issue report only. Read .devcontainer/ and docs/operations/devcontainer.md without editing shared files.

### Acceptance criteria

- [ ] Every documented internal and host endpoint is checked.
- [ ] Port-collision behavior is observed and reported.
- [ ] Development credentials are clearly identified as local-only.
- [ ] The host Docker socket is not mounted.
- [ ] The workspace remains unprivileged and cannot unexpectedly control the host daemon.
- [ ] Startup output and logs do not expose bearer tokens, private keys, personal data, or host-private paths.
- [ ] Security findings use private reporting where disclosure could be harmful.

### Validation commands

- openspec validate validate-devcontainer-onboarding --strict
- git diff --check
- Verify the checks below against a clean clone.
- `make devcontainer-config` and `make compose-config`

## #43 Measure Dev Container startup performance and cache persistence

### Dependencies

- Parent #35

### Owned paths

- GitHub issue report only. Read .devcontainer/ and docs/operations/devcontainer.md without editing shared files.

### Acceptance criteria

- [ ] Record cold image build, first startup, warm reopen, rebuild, Gradle import/build, and `uv sync` timings.
- [ ] Confirm Gradle and `uv` caches persist across container rebuilds.
- [ ] Test whether the documented 4–6 GiB recommendation is sufficient during build, indexing, service startup, and unit tests.
- [ ] Record image size, disk use, peak observed memory, and material repeated downloads.
- [ ] Report only measured bottlenecks with reproducible evidence and focused improvement suggestions.

### Validation commands

- openspec validate validate-devcontainer-onboarding --strict
- git diff --check
- Verify the checks below against a clean clone.
- `make devcontainer-config` and `make compose-config`

## #44 Test Dev Container on Windows and WSL2

### Dependencies

- Parent #35

### Owned paths

- GitHub issue report only. Read .devcontainer/ and docs/operations/devcontainer.md without editing shared files.

### Acceptance criteria

- [ ] Clean build, first startup, warm reopen, and rebuild complete.
- [ ] Repository placement, bind mounts, file ownership, executable bits, and line endings behave correctly.
- [ ] Host networking and all documented forwarded ports work.
- [ ] Gradle and `uv` cache volumes persist across rebuilds.
- [ ] Windows/WSL versions, IDE, timings, and any workaround are reported.

### Validation commands

- openspec validate validate-devcontainer-onboarding --strict
- git diff --check
- Verify the checks below against a clean clone.
- `make devcontainer-config` and `make compose-config`
