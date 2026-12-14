## #20 Production readiness gates

### Dependencies

- Children #23, #24, #25, #26

### Owned paths

- openspec/changes/establish-production-release-gates
- Child issue evidence and release decision

### Acceptance criteria

- [ ] Complete the mapped capability tasks and attach reviewed evidence.
- [ ] Preserve the issue dependencies and do not claim readiness without the declared evidence.
- [ ] Review restore, failure, security and capacity reports from #23–26 before promotion.

### Validation commands

- openspec validate establish-production-release-gates --strict
- git diff --check
- Run each child’s validation commands before closure.

## #23 Reliability, security, and capacity release gates

### Dependencies

- Parent #20

### Owned paths

- .github/workflows/
- infra/
- docs/operations/
- tools/ops/validate_release_gate.py

### Acceptance criteria

- [ ] Restore, migration, dependency-loss, secret-rotation, scanning, rate-limit, and load gates have executable evidence.
- [ ] Release promotion blocks missing critical evidence.

### Validation commands

- `make release-gate`
- `make check`
- `make acceptance-live`
- `production-like security, capacity, restore, and failover drills`
- `security scans`
- `capacity and restore drills`
