## Decisions

## #34

Use the cutover flag to select the coordinator handoff. Keep issue identity distinct from mutable state and preserve the fallback until acceptance. Verify each PR #19 review disposition against its correction.

## Risk, compatibility and rollback

- Do not change public REST, GraphQL, event, persistence, or deployment contracts unless this issue explicitly requires it.
- Keep local checks distinct from production-like evidence.
- Rollback is a scoped revert of the issue’s implementation and documentation changes; do not close or mark dependent issues complete.
