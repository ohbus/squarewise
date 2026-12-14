# resolve-delivery-governance-findings Specification

## Purpose
Keep contributor guidance and coordinator responsibilities consistent through cutover.

## Requirements

### Requirement: #34 Resolve deferred PR #19 governance documentation findings

Reviewers SHALL require verified evidence before closing #34.

#### Scenario: Resolve deferred PR #19 governance documentation findings

- **WHEN** a contributor submits results for #34
- **THEN** all of the following checks pass
  - Make coordinator handoff follow `execution_tracking.cutover_status`.
  - Repair the CONTRIBUTING table-of-contents anchor.
  - Run the DOC-28 Required CI unit command through `uv` in the task detail and registry.
  - Make the Production readiness milestone assignment list unambiguous.
  - Clarify task specification, issue identity, live-state, and migration-mapping authority.
  - Define pre-cutover new-work registration without allocating a deprecated local task ID.
  - Reply to and resolve each corresponding PR #19 review thread when its correction lands.
  - Record validation evidence and the implementation commit in `docs/tasks/progress.md`.
  - Archive the OpenSpec change after all criteria are complete.
