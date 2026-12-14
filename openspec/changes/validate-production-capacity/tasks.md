## #24 1M-user capacity baseline and production-readiness evidence

### Dependencies

- Parent #20
- Blocked by #23

### Owned paths

- docs/operations/capacity-baseline-1m.md
- tests/load/k6/one-million-baseline.js

### Acceptance criteria

- [ ] Document the 1M-user assumptions, rates, SLOs, infrastructure envelope, and mixed k6 profile.
- [ ] Attach reviewed production-like soak, burst, failover, recovery, cost, and saturation evidence.
- [ ] Attach k6 summaries and infrastructure telemetry that prove the documented targets for the declared production-like runs.
- [ ] Attach reviewed cost, recovery-time, and scaling-limit evidence.

### Validation commands

- `make load-k6-validate`
- `k6 run tests/load/k6/one-million-baseline.js`
- `make release-gate`
