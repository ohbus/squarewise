## ADDED Requirements

### Requirement: #30 Require additive error fields after the compatibility window

Reviewers SHALL require verified evidence before closing #30.

#### Scenario: Require additive error fields after the compatibility window

- **WHEN** a contributor submits results for #30
- **THEN** all of the following checks pass
  - contracts/errors/problem.schema.json declares numericCode and errorName as required.
  - All OpenAPI contracts reflect the updated required fields.
  - ProblemDetailsDto in libs/errors enforces non-null numericCode and errorName.
  - All test suites pass cleanly with zero omission warnings.
  - All verification commands execute cleanly.
