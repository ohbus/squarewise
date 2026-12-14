## #92 Automate Project intake and archival

### Dependencies

- Follow-up to #33 and #86. Hosted writes require PROJECT_TOKEN.

### Owned paths

- .github/workflows/project-lifecycle.yml and _reusable-ci.yml
- tools/ci/project_lifecycle.py and tests/tools/test_project_lifecycle.py
- docs/tasks/github-project-setup.md and openspec/changes/automate-project-lifecycle/

### Acceptance criteria

- [ ] Missing open issues enter Project 4 in Backlog with no duplicate cards.
- [ ] Reopened archived issues return without overwriting existing statuses.
- [ ] Only closed Done cards aged at least 14 days are archived.
- [ ] Verify the hosted workflow and a no-op repeat without exposing credentials.

### Validation commands

- `uv run --frozen --no-build python -m unittest tests.tools.test_project_lifecycle`
- `uv run --frozen --no-build python tools/ci/project_lifecycle.py`
- `make workflow-validate python-typecheck`
- `openspec validate --all --strict`
