# GitHub delivery setup

This runbook contains the hosted settings that cannot be represented by a
repository commit. It applies to `ohbus/squarewise` and the user-owned public
project `Squarewise Delivery`.

## Project

Keep [Squarewise Delivery](https://github.com/users/ohbus/projects/4).
Start Here is the landing table for Ready, open, unassigned issues without
external blockers. Delivery uses Backlog, Ready, In Progress, In Review and
Done columns without mandatory grouping. My Work filters by @me. Maintainer
shows priority P0–P3, labels, assignments, release milestone, parent,
sub-issue progress, linked PRs and required Workstream. Preserve hidden
Size, Iteration and Target Date values. Review PRs in GitHub Pull Requests.

Add new issues to Backlog, confirm scope and blockers before Ready, move
assigned work to In Progress and submitted reports or PRs to In Review.
Move closed issues to Done. Recheck readiness when reopening, returning
ready work to Ready. Archive completed items after 14 days.

## Field completeness gate

No issue may be treated as actionable until it has one Project 4 card and the
following values have been checked against its current scope:

| Field | Rule |
| --- | --- |
| Status | One of `Backlog`, `Ready`, `In Progress`, `In Review`, or `Done`; it must match the issue lifecycle. |
| Priority | Required for every card; use `P0`–`P3` based on impact and urgency. |
| Workstream | Required for every card; select at least one configured workstream. |
| Size | Required for every card; use the configured `XS`, `S`, `M`, or `L` estimate. |
| Iteration and Target Date | Required for scheduled work; otherwise record the explicit not-scheduled decision in the issue. |
| Assignee | Backlog and Ready may be unassigned. Assign before work starts. |
| Milestone | Required for release-gated work; otherwise record why it is not applicable. |
| Parent, dependencies, and linked PR | Must match the native relationships and current delivery state; record `None` when independent or not yet available. |

This gate applies on issue creation, reopening, every status transition, PR
handoff, and closure. An unexplained blank, stale value, or contradiction
blocks the transition and must be corrected first. Before changing Project
fields or workflows, audit every card and record the issue number, field,
observed value, correction, and any hosted limitation. The audit must inspect
the live Project data rather than relying on repository snapshots; the
read-only baseline command is:

```sh
uv run --frozen --no-build python tools/ci/project_lifecycle.py --audit
```

Hourly and manual runs audit open issues after reconciliation. Archived cards
do not count toward active membership. Under Contributor notes, start a line
with `Unscheduled.` when both schedule fields are empty. Remove that line
when setting both fields. For submitted reports without a non-draft closing
PR, add `Review report: <evidence link>` during review. Use one type label
matching the native type (docs and epics use Task). Verify milestone,
parent, dependencies and non-closing links manually.
Historical review markers may remain when work returns to Ready; the audit
requires review evidence only while a card is In Review.

The coordinator owns the audit and the hosted correction. Repository changes
must not claim that the gate passes until the live audit has no unexplained
blanks.

## Labels and milestone

Rename compatible default labels and create only this repository taxonomy:

- Type: `type:bug`, `type:feature`, `type:task`, `type:docs`, `type:epic`,
  `type:accessibility`.
- Intake/contribution: `needs-triage`, `needs-info`, `blocked`,
  `good first issue`, `help wanted`.
- Resolution: `duplicate`, `invalid`.

Do not create status, priority, or workstream labels; those values belong to the
Project. Create one milestone named `Production readiness` without a due date.

Include every open issue. Keep native issue types and existing assignments.

## Native hierarchy and dependencies

Convert the existing body links into native relationships:

- Parent #20: #23, #24, #25, #26.
- Parent #21: #28, #29, #30, #31, #32.
- Parent #22: #27, #33.
- #23 blocks #24, #25, and #26.
- #28 blocks #29; #29 blocks #30; #30 blocks #31; #31 blocks #32.

- Parent #35 has children #36–45. #36–44 block #45.

Assign Production readiness to #20, #21, #23–26 and #28–31 only.

## Repository and ruleset settings

Enable auto-merge, allow updating pull-request branches, and automatically
delete merged branches. Keep squash as the only merge method.

After the `Required CI` check has completed at least once on a pull request,
update the default-branch ruleset:

- Keep deletion and non-fast-forward protection.
- Require a pull request and one approval.
- Require resolved review conversations, CodeQL and the GitHub Actions
  `Pull request verification (reusable) / Required CI` result.
- Preserve owner bypass only through a pull request.

Do not enable a merge queue or require CODEOWNERS approval while the repository
has only one permanent maintainer.

## Cutover evidence

Record the Project URL in `registry.yaml.execution_tracking.project_url` and set
`cutover_status` to `complete` only after:

- all open issues are present in the Project;
- fields, views, automations, hierarchy, dependencies, labels, and milestone are
  configured;
- the stable required check has completed and the ruleset requires it; and
- a test issue demonstrates add, close-to-Done, reopen-to-Ready, and archival
  behavior.

## GitHub CLI reconciliation

The master-only Project lifecycle workflow reconciles opened and reopened
issues and sweeps hourly at minute 17 UTC. Native status rules initialize
Backlog, move closed issues to Done and restore Ready after readiness review.
The sweep restores archived open issues and archives Done cards after 14
full days from the last closure. It never writes issue bodies or closes work.

Configure the Actions secret `PROJECT_TOKEN` with dedicated Project write
and public issue read access. Never copy a personal CLI session to Actions.
Preview with `uv run --no-project python tools/ci/project_lifecycle.py`.
Dispatch with `gh workflow run project-lifecycle.yml --ref master`, inspect
the run and repeat the preview to verify no further changes are planned.
Disable the workflow to stop reconciliation. To undo an archive use the
GraphQL unarchive mutation with Project 4's item ID and the Project ID
`PVT_kwHOAMrO1s4BoZDK`.
