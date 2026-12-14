## #34 Resolve deferred PR #19 governance documentation findings

### Dependencies

No native blockers.

### Owned paths

- docs/tasks/README.md
- docs/tasks/details/DOC-28.md
- docs/tasks/github-project-setup.md
- docs/tasks/registry.yaml
- docs/tasks/progress.md
- openspec/changes/resolve-delivery-governance-findings/
- AGENTS.md
- docs/working-agreement.md
- CONTRIBUTING.md

### Acceptance criteria

- [ ] Make coordinator handoff follow `execution_tracking.cutover_status`.
- [ ] Repair the CONTRIBUTING table-of-contents anchor.
- [ ] Run the DOC-28 Required CI unit command through `uv` in the task detail and registry.
- [ ] Make the Production readiness milestone assignment list unambiguous.
- [ ] Clarify task specification, issue identity, live-state, and migration-mapping authority.
- [ ] Define pre-cutover new-work registration without allocating a deprecated local task ID.
- [ ] Reply to and resolve each corresponding PR #19 review thread when its correction lands.
- [ ] Record validation evidence and the implementation commit in `docs/tasks/progress.md`.
- [ ] Archive the OpenSpec change after all criteria are complete.

### Validation commands

- `make workflow-validate`
- `make python-typecheck`
- `git diff --check`
- `openspec validate resolve-delivery-governance-findings --strict`
