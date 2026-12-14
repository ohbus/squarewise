## Decisions

## #45

### Delivery gate

This is a native sub-issue of #35. GitHub's blocked-by relationships are authoritative: reconciliation begins only after all nine independent test reports are complete. Do not begin from partial results unless the parent coordinator explicitly narrows the supported environment matrix.

## Risk, compatibility and rollback

- Do not change public REST, GraphQL, event, persistence, or deployment contracts unless this issue explicitly requires it.
- Keep local checks distinct from production-like evidence.
- Rollback is a scoped revert of the issue’s implementation and documentation changes; do not close or mark dependent issues complete.
