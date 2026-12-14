## #86 Verify the OpenSpec contribution lifecycle and Project transitions

### Dependencies

- Coordinate with #33 and #34 before cutover. PR #85 supplies the publisher and its integration tests.

### Owned paths

- openspec/changes/verify-delivery-lifecycle/
- openspec/specs/delivery-lifecycle/

### Acceptance criteria

- [ ] Verify automatic intake in Backlog, readiness assessment and assignment.
- [ ] Review the preview and merge via a PR after all required checks pass.
- [ ] Confirm publication preserves the contributor note and repeated sync is a no-op.
- [ ] Demonstrate close to Done and reopen to Ready after readiness review.
- [ ] Verify archive link refresh, accepted specification and completed card archival.

### Validation commands

- `gh issue view 86 --json state,body,projectItems,assignees`
- `openspec validate --all --strict`
- `git diff --check`
- After #85 merges, run `uv run --frozen --no-build python -m unittest tests.tools.test_openspec_issues` on the integrated revision.
