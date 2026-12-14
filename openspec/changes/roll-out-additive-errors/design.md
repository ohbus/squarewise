## Decisions

## #29

Deploy tolerant readers first, then shared libraries, Accounts, Expense Core, Notifications and BFF in order. At each service advance through 5%, 25% and 100%. Halt and roll back automatically for a client 5xx increase above 0.05%, p99 degradation above 10 ms, or any serialization failure, malformed or unmapped code. Retain legacy fields and attach each stage’s metrics.

## Risk, compatibility and rollback

- Do not change public REST, GraphQL, event, persistence, or deployment contracts unless this issue explicitly requires it.
- Keep local checks distinct from production-like evidence.
- Rollback is a scoped revert of the issue’s implementation and documentation changes; do not close or mark dependent issues complete.
