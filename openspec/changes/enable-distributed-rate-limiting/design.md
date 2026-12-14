## Decisions

## #26

Use one atomic Redis policy boundary across deployables. Do not retain local counters as an outage fallback. Verify bounded keys and TTL, structured rate-limit responses and query counts with production request paths.

## Risk, compatibility and rollback

- Do not change public REST, GraphQL, event, persistence, or deployment contracts unless this issue explicitly requires it.
- Keep local checks distinct from production-like evidence.
- Rollback is a scoped revert of the issue’s implementation and documentation changes; do not close or mark dependent issues complete.
