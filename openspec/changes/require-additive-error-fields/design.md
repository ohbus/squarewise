## Decisions

## #30

Keep symbolic code required in v1. Before closing the window obtain coordinator and product owner approval, full rollout and rollback evidence from #29, performance, heap and GC evidence from #28, and certification for every supported first- and third-party consumer. Record effective date, support contact and rollback window.

## Risk, compatibility and rollback

- Do not change public REST, GraphQL, event, persistence, or deployment contracts unless this issue explicitly requires it.
- Keep local checks distinct from production-like evidence.
- Rollback is a scoped revert of the issue’s implementation and documentation changes; do not close or mark dependent issues complete.
