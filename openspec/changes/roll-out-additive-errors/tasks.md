## #29 Dual-read and dual-write staged rollout

### Dependencies

- Parent #21
- Blocked by #28

### Owned paths

- infra/deploy/canary/error-rollout-config.yaml
- docs/operations/rollout-verification-ledger.md
- tools/ops/validate_error_rollout.py

### Acceptance criteria

- [ ] All four deployables (Accounts, Expense Core, Notifications, BFF) successfully deploy to 100% traffic emitting additive six-digit error fields.
- [ ] Legacy clients continue operating with zero breaking deserialization errors or status changes.
- [ ] Automated canary analysis shows zero increase in 5xx errors or serialization regressions.
- [ ] Rollback rehearsal succeeds cleanly in staging in < 60 seconds without data corruption.
- [ ] All verification commands execute cleanly.

### Validation commands

- `uv run --frozen --no-build python tools/ops/validate_error_rollout.py`
- `uv run --frozen --no-build python -m unittest tools.ops.test_validate_error_rollout`
- `uv run --frozen --no-build python tools/contracts/validate.py`
- `git diff --check`
