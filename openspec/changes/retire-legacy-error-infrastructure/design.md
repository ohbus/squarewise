## Decisions

## #31

Remove legacy exceptions only after every caller uses the six-digit catalog and governed exception hierarchy. Preserve v1 code derivation and verify no orphan classes or deprecated callers remain.

## Risk, compatibility and rollback

- Do not change public REST, GraphQL, event, persistence, or deployment contracts unless this issue explicitly requires it.
- Keep local checks distinct from production-like evidence.
- Rollback is a scoped revert of the issue’s implementation and documentation changes; do not close or mark dependent issues complete.
