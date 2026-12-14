## ADDED Requirements

### Requirement: #32 Optional future major-version numeric error code

Reviewers SHALL require verified evidence before closing #32.

#### Scenario: Optional future major-version numeric error code

- **WHEN** a contributor submits results for #32
- **THEN** all of the following checks pass
  - Explicit product approval is recorded for the future API-major charter before v2 design begins.
  - ADR clearly documents the v2 error design, deprecation schedule, and parallel routing strategy.
  - Prototype v2 Problem Details schema validates cleanly and passes contract validation.
  - API v1 remains 100% operational and undisturbed by v2 prototype additions.
  - Client migration guide is complete with code samples.
  - All verification commands execute cleanly.
