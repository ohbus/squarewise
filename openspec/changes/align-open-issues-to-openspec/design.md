# Design

## Authority and traceability

GitHub issue numbers remain the task identifiers. Because
`execution_tracking.cutover_status` is currently `pending_project_setup`, the
registry and board remain the live-state fallback; after cutover, the mapped
GitHub issue and `Squarewise Delivery` project own mutable execution state.
This change owns durable scope, acceptance, validation, and evidence only.

Each issue body receives the same canonical OpenSpec link and a capability/task
anchor. Existing dependencies are preserved rather than recreated in prose.
Epics coordinate their child tasks; they do not duplicate child acceptance.

## Capability grouping

| Capability | Issues | Evidence boundary |
| --- | --- | --- |
| Delivery governance | #33–#34 | GitHub authority, issue forms, OpenSpec links, review evidence |
| CI and delivery | #22, #27 | Workflow parsing, changed-scope tests, hosted Required CI |
| Error rollout | #21, #28–#32 | Compatibility, performance, staged rollout, deprecation removal |
| Production readiness | #20, #23–#26 | Restore, security, capacity, WebSocket, rollback evidence |
| Dev Container onboarding | #35–#45 | Independent platform reports and final readiness decision |

## BFF concurrency fix

`SubscriptionInvalidationChannel` keeps its atomic pending counter as the
bounded admission control. Only the Reactor unicast sink call is serialized,
so concurrent producers cannot drive the sink unsafely and the queue capacity
semantics remain unchanged. Completion uses the same lock to avoid racing a
producer. The existing public `LiveUpdateFanout` API and revocation behavior do
not change.

## Risks and rollback

- The umbrella links can become stale if the OpenSpec directory is renamed;
  update issue and PR links in the same commit.
- Hosted CI may expose another platform-specific race; retain the focused test
  and rerun the full JVM matrix before declaring PR #73 ready.
- No backlog issue is closed by this alignment. Each issue remains independently
  actionable and must retain its own evidence before closure.
