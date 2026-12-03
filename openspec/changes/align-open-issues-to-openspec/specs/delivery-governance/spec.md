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
