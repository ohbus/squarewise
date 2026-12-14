## Decisions

## #22

### Completion

The epic is complete when CI has one stable required result, hosted scenarios prove selected-scope behavior, and the `Squarewise Delivery` project is the live execution authority.

## #27

Compute reverse Gradle dependents and run every stream for global changes. Ensure the stable gate distinguishes selected failures from intentional skips. Compare selective PR runs with full master dispatches.

## Risk, compatibility and rollback

- Do not change public REST, GraphQL, event, persistence, or deployment contracts unless this issue explicitly requires it.
- Keep local checks distinct from production-like evidence.
- Rollback is a scoped revert of the issue’s implementation and documentation changes; do not close or mark dependent issues complete.
