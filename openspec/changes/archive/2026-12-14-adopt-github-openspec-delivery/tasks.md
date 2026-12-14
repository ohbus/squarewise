## #33 Establish GitHub-native delivery management

### Dependencies

- Parent #22

### Owned paths

- .github/
- tools/ci/required_ci_gate.py
- tests/tools/test_required_ci_gate.py
- AGENTS.md
- CONTRIBUTING.md
- docs/working-agreement.md
- docs/operations/ci.md
- docs/tasks/README.md
- docs/tasks/github-project-setup.md
- docs/tasks/registry.yaml
- docs/tasks/board.md
- docs/tasks/progress.md
- docs/tasks/details/DOC-28.md
- openspec/
- tools/ci/openspec_issues.py
- tests/tools/test_openspec_issues.py

### Acceptance criteria

- [x] GitHub owns live status, assignment, priority, iteration, milestone, blockers, and scheduling.
- [x] Three active-work epics and the pre-existing ten non-complete tasks are represented without importing completed history.
- [x] Issue forms apply the label taxonomy and include a maintainer task form.
- [x] One stable CI result can be required by the default-branch ruleset.
- [x] Repository guidance assigns one authority per concern with automation limited to generated content and Project lifecycle transitions.
- [x] Hosted configuration evidence and any administrative limitations are recorded.
- [x] Use Start Here, Delivery, My Work and Maintainer views on Project 4. Archive completed items after 14 days.
- [x] Validate and preview generated sections read-only on PRs. Publish after trusted merges, preserving notes and detecting edits by digest.
- [x] Verify one approval, resolved conversations, PR-only bypass, Required CI, CodeQL and approved fork evidence.
- [x] Exercise triage through archive on a test issue before freezing the legacy records.
- [x] Require a Ponytail Ship verdict with zero comments for every PR head, including follow-up changes.

### Validation commands

- `uv run --frozen --no-build python tools/contracts/validate.py`
- `uv run --frozen --no-build python tools/contracts/validate_public_surface.py`
- `make workflow-validate`
- `git diff --check`
- `uv run --frozen --no-build yamllint -d '{extends: relaxed, rules: {truthy: disable, line-length: disable}}' .github`
- `make python-typecheck`
- `uv run --frozen --no-build python -m unittest tests.tools.test_required_ci_gate`
