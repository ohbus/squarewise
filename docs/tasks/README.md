# Task tracking

Squarewise is migrating live execution management to GitHub Issues and the
`Squarewise Delivery` project. The migration deliberately separates mutable
delivery state from durable engineering evidence.

## Authority by concern

| Concern | Authority |
| --- | --- |
| Status, assignee, priority, iteration, milestone, blocker, target date | GitHub issue and project after cutover; registry and board before cutover |
| Durable objective, requirements, scenarios, design, acceptance criteria, validation commands | Linked OpenSpec change after acceptance parity; until then, the task detail remains authoritative for unrepresented requirements |
| Implementation notes and migrated identifier/specification mapping | Task detail under `details/` and `registry.yaml`, kept synchronized with the linked OpenSpec |
| Commands run, results, limitations, commit hashes | `progress.md` |
| External API behavior | `contracts/` |

When acceptance parity has been verified, the linked OpenSpec proposal, design,
capability specification, and task list take precedence for durable content. Until
then, the task detail remains authoritative for any issue-specific requirement
absent from those artifacts, so migration cannot silently remove acceptance
criteria. A GitHub issue body is an execution projection of the durable artifacts
and is refreshed after their requirements or acceptance change. After cutover,
GitHub and the Project own mutable execution state. Before cutover, the registry
and board own that state.

The top-level `execution_tracking` object in `registry.yaml` records the cutover
state and deprecated-alias mapping for migrated issues. While `cutover_status`
is not `complete`, the registry and board remain the fallback for mutable
execution state. After the coordinator records the Project URL and marks the
cutover complete, agents must read live state from the GitHub issue and Project.

## GitHub workflow

Use [Start Here](https://github.com/users/ohbus/projects/4) for available
work, Delivery for Status, My Work for assignments and Maintainer for triage.
See [Project setup](github-project-setup.md). Use native parents and blockers.
Reserve the blocked label for external dependencies. Use Refs for partial
work and Closes only after acceptance.

Every issue must have exactly one Project card with current metadata before it
is actionable. The coordinator must verify all configured fields before each
status transition: `Status`, `Priority`, `Workstream`, and `Size` are always
required; scheduling, milestone, assignment, hierarchy, and linked-PR fields
are required when applicable and must otherwise have an explicit recorded
reason. An unexplained blank blocks the transition, PR handoff, or closure.
Use the [field completeness gate](github-project-setup.md#field-completeness-gate)
for the field matrix and audit procedure.

Before cutover the coordinator registers new work by GitHub number on the
fallback board with a linked OpenSpec proposal. After cutover this directory
is frozen. GitHub owns issue identity, discussion and assignment. Project
owns status and priority. OpenSpec changes own proposals and tasks, published
specifications own accepted behavior, and contracts own public schemas.
Store evidence in issues, PRs, CI and OpenSpec archives after cutover.

## Migration boundary

The 251 tasks completed before DOC-28 remain repository history and are not
recreated as closed GitHub issues. Their local IDs and the IDs of work migrated
during DOC-28 are deprecated aliases retained only for traceability. New work
uses its GitHub issue number and linked OpenSpec change. The issue body is the
executable projection and does not allocate a local task ID. No two-way status
synchronization service is used.
