## ADDED Requirements

### Requirement: #20 Production readiness gates

Reviewers SHALL require verified evidence before closing #20.

#### Scenario: Production readiness gates

- **WHEN** a contributor submits results for #20
- **THEN** all of the following checks pass
  - Complete the mapped capability tasks and attach reviewed evidence.
  - Preserve the issue dependencies and do not claim readiness without the declared evidence.
  - Review restore, failure, security and capacity reports from #23–26 before promotion.

### Requirement: #23 Reliability, security, and capacity release gates

Reviewers SHALL require verified evidence before closing #23.

#### Scenario: Reliability, security, and capacity release gates

- **WHEN** a contributor submits results for #23
- **THEN** all of the following checks pass
  - Restore, migration, dependency-loss, secret-rotation, scanning, rate-limit, and load gates have executable evidence.
  - Release promotion blocks missing critical evidence.
