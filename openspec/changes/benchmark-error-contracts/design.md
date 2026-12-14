## Decisions

## #21

Limit work to the listed paths. Review contract changes first. Keep implementation and verification evidence separate.

## #28

Limit work to the listed paths. Review contract changes first. Keep implementation and verification evidence separate.

## Risk, compatibility and rollback

- Do not change public REST, GraphQL, event, persistence, or deployment contracts unless this issue explicitly requires it.
- Keep local checks distinct from production-like evidence.
- Rollback is a scoped revert of the issue’s implementation and documentation changes; do not close or mark dependent issues complete.
