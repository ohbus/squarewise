## #21 Six-digit error rollout

### Dependencies

- Children #28, #29, #30, #31, #32

### Owned paths

- openspec/changes/benchmark-error-contracts
- Child issue evidence and release decision

### Acceptance criteria

- [ ] Complete the mapped capability tasks and attach reviewed evidence.
- [ ] Preserve the issue dependencies and do not claim readiness without the declared evidence.
- [ ] Verify the #28–32 rollout sequence, v1 compatibility and explicit v2 product decision.

### Validation commands

- openspec validate benchmark-error-contracts --strict
- git diff --check
- Run each child’s validation commands before closure.

## #28 Performance, allocation, and regional load evidence

### Dependencies

- Parent #21

### Owned paths

- tools/benchmarks/jmh/
- tests/performance/k6/error_storm_test.js
- docs/operations/performance-budget-evidence.md

### Acceptance criteria

- [ ] JMH benchmarks demonstrate static error lookup occurs in < 50ns with 0 bytes allocated per lookup.
- [ ] Under sustained 2,500 errors/second load, p99 latency for error responses remains < 25ms.
- [ ] Concurrent happy-path 2xx request latencies degrade by < 5% during an active error storm.
- [ ] JVM heap stabilizes under error injection without continuous upward memory drift (zero memory leak).
- [ ] Complete benchmark reports and profiling charts are documented and approved.
- [ ] Validation commands execute cleanly.

### Validation commands

- `./gradlew :tools:benchmarks:jmh:jmh --no-daemon`
- `make load-k6-validate`
- `uv run --frozen --no-build python tools/contracts/validate.py`
- `git diff --check`
