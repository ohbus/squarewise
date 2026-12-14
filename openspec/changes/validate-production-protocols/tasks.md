## #25 Production and WebSocket protocol validation follow-up

### Dependencies

- Parent #20
- Blocked by #23

### Owned paths

- docs/quality/production-validation.md

### Acceptance criteria

- [ ] Approved production-like environment and test-data policy exist.
- [ ] Capacity, failover, restore, security-scan, and rollback evidence is captured with thresholds and artifacts.
- [ ] WebSocket malformed-frame, duplicate-operation, backpressure, replay-after-reconnect, timeout, and retry semantics are defined or accepted as limitations.
- [ ] Results are linked from quality matrices without relabeling local Docker evidence as production evidence.

### Validation commands

- `make security-hygiene`
- `make load-k6-validate`
- `make load-k6`
- `approved failover, restore, rollback, and WebSocket conformance procedures`
- `git diff --check`
- `approved deployment failover/restore and rollback procedures`
- `approved WebSocket protocol/conformance suite`
