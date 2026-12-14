# Design

## Authority and traceability

GitHub issue numbers remain the task identifiers. Because
`execution_tracking.cutover_status` is currently `pending_project_setup`, the
registry and board remain the live-state fallback; after cutover, the mapped
GitHub issue and `Squarewise Delivery` project own mutable execution state.
The linked OpenSpec proposal, design, capability specifications, and task list
own durable requirements, scenarios, design decisions, acceptance criteria,
validation commands, and evidence history once their content has parity with
the mapped task. Task details and the registry retain synchronized
implementation notes and migrated mappings.

If copies differ after parity is verified, the linked OpenSpec wins for durable
content. Before parity, the task detail remains authoritative for any
issue-specific requirement absent from the linked capability or task content;
the OpenSpec migration cannot silently remove that requirement. GitHub and the
Project win for mutable execution fields after cutover, while the registry and
board win for those fields before cutover. An issue body is an executable
projection of the linked OpenSpec, so it is refreshed after durable content
changes and cannot independently change requirements, acceptance, ownership, or
dependencies.

Parity is an explicit migration gate. For example, ERRC-31 remains governed by
its task detail until the linked change includes its future API-major charter,
product-approval gate, and issue-specific acceptance. OPS-22 likewise retains
its task-detail requirements for k6 summaries, infrastructure telemetry, and
reviewed cost, recovery-time, and scaling-limit evidence until those criteria
are represented in the linked OpenSpec.

Each issue body receives the same canonical OpenSpec link and a capability/task
anchor. Existing dependencies are preserved rather than recreated in prose.
Epics coordinate their child tasks; they do not duplicate child acceptance.

## Issue body projection

Each issue body SHALL use the `OpenSpec Change Issue` structure with these
sections: Objective, Source and Evidence, Requirements and Scenarios, Design,
Dependencies and Mapping, Owned Paths, Acceptance Criteria, Validation and
Evidence, Risk/Compatibility/Rollback, and Tracking and Authority. The body
includes the complete relevant capability specification and issue-specific
acceptance criteria so a maintainer can execute the task from GitHub without
opening another page.

The issue body SHALL include enough of the linked OpenSpec to execute the task
without reconstructing requirements from issue history. It SHALL be refreshed
when the linked OpenSpec changes, MUST NOT mark an acceptance item complete
without evidence, and MUST NOT change durable requirements by implication.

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
