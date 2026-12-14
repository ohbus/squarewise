## #31 Retire legacy error infrastructure while retaining API v1

### Dependencies

- Parent #21
- Blocked by #30

### Owned paths

- libs/errors/src/main/kotlin/com/subhrodip/squarewise/errors/
- libs/security/src/main/kotlin/com/subhrodip/squarewise/security/
- app/accounts/src/
- app/expense-core/src/
- app/bff/src/
- contracts/errors/error-catalog.yaml
- contracts/errors/error-catalog.schema.json
- tools/codegen/generate_error_catalogs.py
- tools/errors/validate_catalog.py
- docs/architecture/error-code-standard.md

### Acceptance criteria

- [ ] Zero references to legacy ERR_XX enums remain in app/ and libs/.
- [ ] Public API v1 Problem Details continue emitting the correct symbolic code (NOT_FOUND, UNAUTHORIZED, etc.) derived from catalog metadata.
- [ ] All service and library test suites compile and pass without deprecation warnings.
- [ ] Repository dependency and package graph is clean of orphaned legacy classes.
- [ ] All verification commands execute cleanly.

### Validation commands

- `./gradlew test jacocoTestReport --rerun-tasks --no-daemon`
- `uv run --frozen --no-build python tools/contracts/validate.py`
- `git diff --check`
