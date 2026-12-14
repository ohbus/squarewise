## ADDED Requirements

### Requirement: #24 1M-user capacity baseline and production-readiness evidence

Reviewers SHALL require verified evidence before closing #24.

#### Scenario: 1M-user capacity baseline and production-readiness evidence

- **WHEN** a contributor submits results for #24
- **THEN** all of the following checks pass
  - Document the 1M-user assumptions, rates, SLOs, infrastructure envelope, and mixed k6 profile.
  - Attach reviewed production-like soak, burst, failover, recovery, cost, and saturation evidence.
  - Attach k6 summaries and infrastructure telemetry that prove the documented targets for the declared production-like runs.
  - Attach reviewed cost, recovery-time, and scaling-limit evidence.
