## ADDED Requirements

### Requirement: #26 Distributed Redis rate limiting and request-path security controls

Reviewers SHALL require verified evidence before closing #26.

#### Scenario: Distributed Redis rate limiting and request-path security controls

- **WHEN** a contributor submits results for #26
- **THEN** all of the following checks pass
  - One provider-neutral atomic rate-limiter port and policy model is used by covered boundaries.
  - Redis is the only runtime rate-limit store; keys are bounded, namespaced, TTL-bound, and contain no raw sensitive values.
  - Login, refresh, notification delivery, GraphQL, WebSocket admission, and selected public API policies execute in their real paths.
  - Redis outage behavior fails closed with the existing structured 429/RATE_LIMITED contract and bounded Retry-After metadata.
  - Ordinary locally validated bearer requests perform no Accounts identity lookup; query-count evidence is recorded.
  - Unit, integration, contract, live E2E, security-hygiene, and load evidence is recorded at its declared scope.
  - Intentionally skipped E2E streams do not fail the aggregate gate or appear as passed; selected failures still fail it.
