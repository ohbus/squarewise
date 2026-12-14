## Decisions

## #32

Obtain product approval of the API-major charter before design. Keep the prototype isolated from v1 routing and record parallel support, deprecation and rollback in the ADR.

## Risk, compatibility and rollback

- Do not change public REST, GraphQL, event, persistence, or deployment contracts unless this issue explicitly requires it.
- Keep local checks distinct from production-like evidence.
- Rollback is a scoped revert of the issue’s implementation and documentation changes; do not close or mark dependent issues complete.
