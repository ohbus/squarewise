## #22 CI efficiency and delivery workflow

### Dependencies

- Children #27, #33

### Owned paths

- openspec/changes/enable-changed-scope-ci
- Child issue evidence and release decision

### Acceptance criteria

- [ ] Complete the mapped capability tasks and attach reviewed evidence.
- [ ] Preserve the issue dependencies and do not claim readiness without the declared evidence.
- [ ] Review #27 selection and full master evidence with the stable Required CI result.

### Validation commands

- openspec validate enable-changed-scope-ci --strict
- git diff --check
- Run each child’s validation commands before closure.

## #27 Changed-scope PR and branch CI with full master verification

### Dependencies

- Parent #22

### Owned paths

- .github/workflows/_reusable-ci.yml
- .github/workflows/ci-pr.yml
- .github/workflows/ci-branch.yml
- .github/workflows/ci-master.yml
- tools/ci/changed_scope.py
- tests/tools/test_changed_scope.py
- docs/operations/ci.md
- docs/operations/intellij.md
- docs/implementation/technology-decisions.md
- settings.gradle.kts
- gradle.properties

### Acceptance criteria

- [ ] PR and non-master branch runs select changed modules plus reverse Gradle dependents and affected E2E streams.
- [ ] Master and manual master runs select the complete verification matrix and all E2E streams.
- [ ] The E2E gate evaluates selected streams only, does not fail on intentional skips, and fails on selected, preflight, or artifact failures.
- [ ] Global repository-wide checks remain explicitly documented as global checks.
- [ ] The Gradle build applies Develocity plugin 4.5.0; CI Gradle invocations publish tagged Build Scans without affecting local publication behavior.
- [ ] Local scope tests, typed tooling checks, workflow parsing, contract validation, and hosted scenario evidence are recorded.

### Validation commands

- `uv run --frozen --no-build python -m unittest tests/tools/test_changed_scope.py`
- `uv run --frozen --no-build mypy tools/ci tests/tools/test_changed_scope.py`
- `make workflow-validate`
- `uv run --frozen --no-build python tools/contracts/validate.py`
- `git diff --check`
- `uv run --frozen --no-build yamllint -d '{extends: relaxed, rules: {truthy: disable, line-length: disable}}' .github/workflows`
- `uv run --frozen --no-build python tools/contracts/validate_public_surface.py`
