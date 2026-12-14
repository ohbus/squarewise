## ADDED Requirements

### Requirement: #21 Six-digit error rollout

Reviewers SHALL require verified evidence before closing #21.

#### Scenario: Six-digit error rollout

- **WHEN** a contributor submits results for #21
- **THEN** all of the following checks pass
  - Complete the mapped capability tasks and attach reviewed evidence.
  - Preserve the issue dependencies and do not claim readiness without the declared evidence.
  - Verify the #28–32 rollout sequence, v1 compatibility and explicit v2 product decision.

### Requirement: #28 Performance, allocation, and regional load evidence

Reviewers SHALL require verified evidence before closing #28.

#### Scenario: Performance, allocation, and regional load evidence

- **WHEN** a contributor submits results for #28
- **THEN** all of the following checks pass
  - JMH benchmarks demonstrate static error lookup occurs in < 50ns with 0 bytes allocated per lookup.
  - Under sustained 2,500 errors/second load, p99 latency for error responses remains < 25ms.
  - Concurrent happy-path 2xx request latencies degrade by < 5% during an active error storm.
  - JVM heap stabilizes under error injection without continuous upward memory drift (zero memory leak).
  - Complete benchmark reports and profiling charts are documented and approved.
  - Validation commands execute cleanly.
