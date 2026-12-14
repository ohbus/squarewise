# Delivery governance Specification

## Purpose

Keep every open GitHub task traceable to one durable OpenSpec capability while
preserving the repository's pre-cutover authority boundary.

## ADDED Requirements

### Requirement: Open issue traceability

Every open issue in the aligned backlog SHALL identify the canonical OpenSpec
change, its capability, acceptance boundary, and evidence location.

#### Scenario: Maintainer opens an aligned issue

- **WHEN** a maintainer opens issue #20–#45
- **THEN** the issue body links this change and identifies its mapped task

### Requirement: Authority follows cutover

Mutable execution state SHALL remain with the registry/board until
`execution_tracking.cutover_status` is complete and SHALL move to GitHub/project
state only after that transition.

#### Scenario: Work starts before cutover

- **WHEN** a task is started while cutover is pending
- **THEN** the registry/board remains authoritative for live state and the issue
  remains the identity and traceability pointer

### Requirement: Issue bodies are executable OpenSpec projections

Every aligned issue SHALL contain the relevant capability requirements and
scenarios, issue-specific design boundaries, dependencies, owned paths,
acceptance criteria, validation commands, evidence location, and rollback
guidance in the `OpenSpec Change Issue` structure.

#### Scenario: Maintainer executes an aligned issue

- **WHEN** a maintainer opens issue #20–#45
- **THEN** the body contains enough relevant OpenSpec detail to execute and
  validate the task without reconstructing the requirement from issue history

### Requirement: Migration preserves task-specific acceptance

The linked OpenSpec SHALL NOT become the sole authority for a migrated task
until its capability and task content represents every issue-specific acceptance
criterion. Until parity is verified, the task detail SHALL remain authoritative
for any criterion absent from the linked OpenSpec.

#### Scenario: A linked change omits a task-specific gate

- **WHEN** an issue-specific acceptance criterion is absent from the linked
  capability or task content
- **THEN** the task detail remains authoritative for that criterion and the
  issue projection SHALL preserve it

#### Scenario: The repository specification changes

- **WHEN** the linked OpenSpec proposal, design, capability specification, or
  task evidence changes
- **THEN** the issue body is refreshed as an execution projection while the
  repository artifacts remain the durable source of truth
