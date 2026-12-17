## #106 Remediate CodeQL secret-output findings

### Dependencies

- None.

### Owned paths

- tools/ops/generate_secrets.py
- tools/ops/test_generate_secrets.py
- infra/local/.env.generated
- .gitignore
- Makefile
- README.md
- docs/operations/ci.md
- docs/tasks/details/SEC-02.md

### Acceptance criteria

- [ ] Generated secret values are never written to stdout.
- [ ] The default file is ignored and restricted to owner read/write permissions.
- [ ] env, export, and json formats remain available in the generated file.
- [ ] Invalid or unwritable output paths return non-zero.
- [ ] Typed regression tests cover formats, keys, permissions, stdout redaction, and failure behavior.

### Validation commands

- `uv run --frozen --no-build python -m unittest tools.ops.test_generate_secrets`
- `make python-typecheck`
- `make security-hygiene`
- `make workflow-validate`
- `git diff --check`
