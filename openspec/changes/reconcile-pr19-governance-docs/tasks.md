# Tasks

## 1. Reconcile governance documents

- [ ] 1.1 Update AGENTS.md and docs/tasks/README.md so coordinator handoff, GitHub authority, registry fallback, durable specifications, and verification evidence agree; verify with make workflow-validate.
- [ ] 1.2 Repair the CONTRIBUTING.md table-of-contents anchor and verify all referenced anchors with repository documentation/workflow validation.
- [ ] 1.3 Replace the DOC-28 required CI unit command with its uv invocation in docs/tasks/details/DOC-28.md and docs/tasks/registry.yaml; verify the two paths contain the same command and make python-typecheck passes.
- [ ] 1.4 Make the Production readiness milestone assignment list unambiguous in docs/tasks/github-project-setup.md and linked task documentation; verify issue and milestone references remain valid through task/contract validation.
- [ ] 1.5 Clarify the authority for task specification, issue identity, live execution state, and migration mapping across the owned governance documents; verify no document assigns two authorities to the same concern.
- [ ] 1.6 Define pre-cutover registration for new work without allocating a deprecated local task ID; verify the workflow names Issue #34 as the live identifier and preserves the registry only as the documented fallback.
- [ ] 1.7 Reply to and resolve each corresponding PR #19 review thread after its correction lands, naming the exact file/section and commit; verify gh reports no unresolved thread for the completed corrections.

## 2. Verify and record completion

- [ ] 2.1 Run make workflow-validate, make python-typecheck, and git diff --check; retain the exact results as task evidence.
- [ ] 2.2 Add a dated verification entry to docs/tasks/progress.md naming Issue #34, the corrected paths, validation commands, review-thread status, limitations, and commit hash.

## Workflow follow-up

- Archive reconcile-pr19-governance-docs after all tracked tasks are complete and Issue #34 acceptance is satisfied.
- Update Issue #34 with the final commit, validation evidence, and archive location before closing it.
