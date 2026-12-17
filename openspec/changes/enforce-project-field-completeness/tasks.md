## #108 Enforce Project field completeness

### Acceptance criteria

- [ ] Snapshot and correct open cards while preserving volunteers and existing relationships.
- [ ] Report metadata gaps by issue hourly and manually without writing from the audit.
- [ ] Verify regression tests and live results before handoff.

### Dependencies

Existing Project token and lifecycle workflow. PR #107 supplies the #106 preview mapping.

### Owned paths

AGENTS.md, docs/tasks, docs/working-agreement.md, tools/ci/project_lifecycle.py, tests/tools/test_project_lifecycle.py, .github/workflows/project-lifecycle.yml and this change.

### Validation commands
openspec validate --all --strict
uv run --frozen --no-build python -m unittest tests.tools.test_project_lifecycle tests.tools.test_openspec_issues
uv run --frozen --no-build python tools/ci/openspec_issues.py preview
make python-typecheck
make workflow-validate
git diff --check
