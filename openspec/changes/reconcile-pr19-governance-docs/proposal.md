# Proposal

## Why

Issue #34 tracks documentation findings deferred from merged PR #19, but its
acceptance criteria are not currently represented by a durable OpenSpec change.
This alignment prevents the GitHub issue, repository governance documents, and
implementation checklist from drifting apart while the repository completes its
GitHub-native tracking migration.

## What Changes

- Create a documentation-only OpenSpec change for Issue #34.
- Reconcile coordinator handoff, authority boundaries, milestone wording, and
  pre-cutover work registration across the owned governance documents.
- Synchronize the DOC-28 validation command in its task detail and registry.
- Record validation evidence and reply to the corresponding PR #19 review
  threads when each correction lands.
- Keep Issue #34 as the issue identity and live task pointer. Its execution
  authority is conditional: while execution_tracking.cutover_status is
  pending_project_setup, the registry and board remain authoritative for live
  status; after cutover, Issue #34 and the linked project become authoritative.
  Do not allocate a new local task identifier.

## Capabilities

### New Capabilities

None. This is a documentation and delivery-tracking change, so the change
declares skip_specs: true.

### Modified Capabilities

None.

## Impact

Only governance, task-tracking, and verification documents are affected:
AGENTS.md, CONTRIBUTING.md, docs/tasks/README.md,
docs/tasks/details/DOC-28.md, docs/tasks/github-project-setup.md,
docs/tasks/registry.yaml, and docs/tasks/progress.md. No application
runtime behavior, API contract, dependency, or database schema changes are
planned.
