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
sub-issue progress, linked PRs and optional Workstream. Preserve hidden
Size, Iteration and Target Date values. Review PRs in GitHub Pull Requests.

Add new issues to Backlog, confirm scope and blockers before Ready, move
assigned work to In Progress and submitted reports or PRs to In Review.
Move closed issues to Done. Recheck readiness when reopening, returning
ready work to Ready. Archive completed items after 14 days.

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
