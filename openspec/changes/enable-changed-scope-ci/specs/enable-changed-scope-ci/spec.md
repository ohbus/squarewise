## ADDED Requirements

### Requirement: #22 CI efficiency and delivery workflow

Reviewers SHALL require verified evidence before closing #22.

#### Scenario: CI efficiency and delivery workflow

- **WHEN** a contributor submits results for #22
- **THEN** all of the following checks pass
  - Complete the mapped capability tasks and attach reviewed evidence.
  - Preserve the issue dependencies and do not claim readiness without the declared evidence.
  - Review #27 selection and full master evidence with the stable Required CI result.

### Requirement: #27 Changed-scope PR and branch CI with full master verification

Reviewers SHALL require verified evidence before closing #27.

#### Scenario: Changed-scope PR and branch CI with full master verification

- **WHEN** a contributor submits results for #27
- **THEN** all of the following checks pass
  - PR and non-master branch runs select changed modules plus reverse Gradle dependents and affected E2E streams.
  - Master and manual master runs select the complete verification matrix and all E2E streams.
  - The E2E gate evaluates selected streams only, does not fail on intentional skips, and fails on selected, preflight, or artifact failures.
  - Global repository-wide checks remain explicitly documented as global checks.
  - The Gradle build applies Develocity plugin 4.5.0; CI Gradle invocations publish tagged Build Scans without affecting local publication behavior.
  - Local scope tests, typed tooling checks, workflow parsing, contract validation, and hosted scenario evidence are recorded.
