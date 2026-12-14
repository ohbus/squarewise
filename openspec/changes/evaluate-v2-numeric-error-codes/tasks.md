## #32 Optional future major-version numeric error code

### Dependencies

- Parent #21
- Blocked by #31

### Owned paths

- contracts/rest/v2/
- docs/architecture/decisions/adr-v2-error-code-breaking-change.md
- docs/api/migration-notices/v2-numeric-error-code-migration.md

### Acceptance criteria

- [ ] Explicit product approval is recorded for the future API-major charter before v2 design begins.
- [ ] ADR clearly documents the v2 error design, deprecation schedule, and parallel routing strategy.
- [ ] Prototype v2 Problem Details schema validates cleanly and passes contract validation.
- [ ] API v1 remains 100% operational and undisturbed by v2 prototype additions.
- [ ] Client migration guide is complete with code samples.
- [ ] All verification commands execute cleanly.

### Validation commands

- `uv run --frozen --no-build python tools/contracts/validate.py`
- `git diff --check`
