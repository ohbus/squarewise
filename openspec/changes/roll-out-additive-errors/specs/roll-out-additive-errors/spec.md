## ADDED Requirements

### Requirement: #29 Dual-read and dual-write staged rollout

Reviewers SHALL require verified evidence before closing #29.

#### Scenario: Dual-read and dual-write staged rollout

- **WHEN** a contributor submits results for #29
- **THEN** all of the following checks pass
  - All four deployables (Accounts, Expense Core, Notifications, BFF) successfully deploy to 100% traffic emitting additive six-digit error fields.
  - Legacy clients continue operating with zero breaking deserialization errors or status changes.
  - Automated canary analysis shows zero increase in 5xx errors or serialization regressions.
  - Rollback rehearsal succeeds cleanly in staging in < 60 seconds without data corruption.
  - All verification commands execute cleanly.
