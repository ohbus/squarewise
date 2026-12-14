## #26 Distributed Redis rate limiting and request-path security controls

### Dependencies

- Parent #20
- Blocked by #23

### Owned paths

- libs/security/
- app/accounts/
- app/notifications/
- app/bff/
- infra/local/
- tests/e2e/
- tests/load/
- Makefile
- .github/workflows/_reusable-ci.yml
- docs/architecture/
- docs/security/
- docs/operations/
- docs/quality/

### Acceptance criteria

- [ ] One provider-neutral atomic rate-limiter port and policy model is used by covered boundaries.
- [ ] Redis is the only runtime rate-limit store; keys are bounded, namespaced, TTL-bound, and contain no raw sensitive values.
- [ ] Login, refresh, notification delivery, GraphQL, WebSocket admission, and selected public API policies execute in their real paths.
- [ ] Redis outage behavior fails closed with the existing structured 429/RATE_LIMITED contract and bounded Retry-After metadata.
- [ ] Ordinary locally validated bearer requests perform no Accounts identity lookup; query-count evidence is recorded.
- [ ] Unit, integration, contract, live E2E, security-hygiene, and load evidence is recorded at its declared scope.
- [ ] Intentionally skipped E2E streams do not fail the aggregate gate or appear as passed; selected failures still fail it.

### Validation commands

- `./gradlew :libs:security:test :app:accounts:test :app:notifications:test :app:bff:test --rerun-tasks --no-daemon`
- `make compose-config`
- `make workflow-validate`
- `make e2e-all`
- `make security-hygiene`
- `make load-k6-validate`
- `git diff --check`
