## Decisions

## #20

Record the reviewed go/no-go decision after #23–26. Distinguish local smoke checks from production-like acceptance and identify unresolved blockers.

## #23

Require executable gate reports for each failure mode before promotion. Reject missing critical artifacts. Report any local-only validation separately from restore and deployment drills.

## Risk, compatibility and rollback

- Do not change public REST, GraphQL, event, persistence, or deployment contracts unless this issue explicitly requires it.
- Keep local checks distinct from production-like evidence.
- Rollback is a scoped revert of the issue’s implementation and documentation changes; do not close or mark dependent issues complete.
