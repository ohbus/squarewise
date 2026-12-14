## ADDED Requirements

### Requirement: #31 Retire legacy error infrastructure while retaining API v1

Reviewers SHALL require verified evidence before closing #31.

#### Scenario: Retire legacy error infrastructure while retaining API v1

- **WHEN** a contributor submits results for #31
- **THEN** all of the following checks pass
  - Zero references to legacy ERR_XX enums remain in app/ and libs/.
  - Public API v1 Problem Details continue emitting the correct symbolic code (NOT_FOUND, UNAUTHORIZED, etc.) derived from catalog metadata.
  - All service and library test suites compile and pass without deprecation warnings.
  - Repository dependency and package graph is clean of orphaned legacy classes.
  - All verification commands execute cleanly.
