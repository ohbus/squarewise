## #92 Automate Project intake and archival

### Dependencies

- Follow-up to #33 and #86. Hosted writes require PROJECT_TOKEN.

### Owned paths

- .github/workflows/project-lifecycle.yml and _reusable-ci.yml
- tools/ci/project_lifecycle.py and tests/tools/test_project_lifecycle.py
- docs/tasks/github-project-setup.md and openspec/changes/automate-project-lifecycle/

### Acceptance criteria

- [x] Missing open issues enter Project 4 in Backlog with no duplicate cards.
- [x] Reopened archived issues return without overwriting existing statuses.
- [x] Only closed Done cards aged at least 14 days are archived.
- [x] Verify the hosted workflow and a no-op repeat without exposing credentials.

## Verification evidence

- PR #100 merged at `160485a2d1380d2cd260d2243eb5d6d98e1ed60a` with Ponytail review Ship and zero comments.
- Hosted issue-open run `49421410214` added exactly one Project 4 card through the native GraphQL mutation using `PROJECT_TOKEN`.
- Hosted repeat dispatch `49421507093` succeeded with no project mutation output, proving the no-op repeat and duplicate prevention.
- The documentation-only follow-up checks passed after the repository concurrency retry (`49422161183`).
- Temporary verification issues were closed and their cards archived after evidence collection.
- Boundary and unit tests cover reopen preservation and the 14-day archival rule. A live 14-day wait was not performed.

### Validation commands

- `uv run --frozen --no-build python -m unittest tests.tools.test_project_lifecycle`
- `uv run --no-project python tools/ci/project_lifecycle.py`
- `make workflow-validate python-typecheck`
- `openspec validate --all --strict`
