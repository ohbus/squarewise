## Decisions

## #21

Gate each stage on its predecessor from #28 through #32. Maintain symbolic API v1 codes throughout. The optional v2 proposal requires explicit product approval.

## #28

Compare error-storm results with an immediately preceding valid-operation baseline. Capture JMH allocation, regional latency, GC and retained heap. Separate warm-up, sustained measurements and local smoke results.

## Risk, compatibility and rollback

- Do not change public REST, GraphQL, event, persistence, or deployment contracts unless this issue explicitly requires it.
- Keep local checks distinct from production-like evidence.
- Rollback is a scoped revert of the issue’s implementation and documentation changes; do not close or mark dependent issues complete.
