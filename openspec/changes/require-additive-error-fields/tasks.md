## #30 Require additive error fields after the compatibility window

### Dependencies

- Parent #21
- Blocked by #29

### Owned paths

- contracts/errors/problem.schema.json
- contracts/rest/accounts.openapi.json
- contracts/rest/expense-core.openapi.json
- contracts/rest/notifications.openapi.json
- docs/api/migration-notices/v1-error-compatibility-window.md
- libs/errors/src/main/kotlin/com/subhrodip/squarewise/errors/web/ProblemDetailsDto.kt
- libs/errors/src/main/kotlin/com/subhrodip/squarewise/errors/http/GlobalErrorHandler.kt
- libs/errors/src/main/kotlin/com/subhrodip/squarewise/errors/graphql/GraphQLExtensionsFormatter.kt
- app/bff/src/main/kotlin/com/subhrodip/squarewise/bff/errors/UpstreamProblemDecoder.kt
- tools/contracts/validate_openapi_parity.py
- tests/tools/test_error_validators.py

### Acceptance criteria

- [ ] contracts/errors/problem.schema.json declares numericCode and errorName as required.
- [ ] All OpenAPI contracts reflect the updated required fields.
- [ ] ProblemDetailsDto in libs/errors enforces non-null numericCode and errorName.
- [ ] All test suites pass cleanly with zero omission warnings.
- [ ] All verification commands execute cleanly.

### Validation commands

- `uv run --frozen --no-build python tools/contracts/validate.py`
- `make contracts`
- `git diff --check`
