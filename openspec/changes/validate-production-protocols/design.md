## Decisions

## #25

Record the approved environment, dataset, thresholds and tested SHA. Capture WebSocket frames and recovery outcomes with credentials redacted. Link each limitation to an explicit acceptance decision.

## Risk, compatibility and rollback

- Do not change public REST, GraphQL, event, persistence, or deployment contracts unless this issue explicitly requires it.
- Keep local checks distinct from production-like evidence.
- Rollback is a scoped revert of the issue’s implementation and documentation changes; do not close or mark dependent issues complete.
