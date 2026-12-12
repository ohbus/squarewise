# Tasks

## 1. Canonical OpenSpec and governance

- [x] 1.1 Consolidate Issue #34's proposal, design, and checklist here; remove
  the duplicate active change after all links are updated.
- [x] 1.2 Add the canonical OpenSpec link and capability/task mapping to issues
  #20–#45 with `gh`, preserving metadata and dependencies.
- [x] 1.3 Update PR #73 title/body to describe this umbrella change and retain
  `Refs` links rather than auto-closing backlog issues.
- [x] 1.4 Keep pre-cutover registry/board authority explicit and record the
  Issue #34 review-thread evidence.
- [x] 1.5 Rewrite issues #20–#45 using the complete relevant OpenSpec issue-body
  projection without changing their state, dependencies, or ownership; preserve
  OPS-22's k6-summary and infrastructure-telemetry gates in issue #24, requiring
  those artifacts to prove the documented targets, and preserve ERRC-31's future
  API-major product-approval gate in issue #32, with each task detail remaining
  authoritative until acceptance parity is verified.
- [x] 1.6 Apply the `openspec` label to issues #20–#45 and verify existing
  semantic labels, milestones, assignees, and native sub-issues are preserved.
- [x] 1.7 Verify every rewritten body has the required OpenSpec sections and is
  synchronized with the canonical capability and task mapping.
- [x] 1.8 Define the acceptance-parity gate, preserve task-detail authority for
  unmigrated criteria, and map legacy OPS-20 to the linked umbrella change.

## 2. CI and delivery (#22, #27)

- [ ] 2.1 Preserve changed-scope selection, reverse dependents, E2E selection,
  and the stable Required CI gate as the acceptance boundary.
- [ ] 2.2 Record local and hosted workflow evidence without claiming full-master
  verification from a selective PR run.

## 3. Error-contract rollout (#21, #28–#32)

- [ ] 3.1 Execute the dependency chain #28 → #29 → #30 → #31 → #32.
- [ ] 3.2 Keep API v1 symbolic compatibility while measuring performance,
  staging additive fields, removing legacy infrastructure, and documenting any
  future numeric-code decision.
- [ ] 3.3 Attach reviewed reports and rollback evidence to the corresponding
  GitHub issues before changing their live state.

## 4. Production readiness (#20, #23–#26)

- [ ] 4.1 Complete #23 release-gate evidence before its children #24–#26.
- [ ] 4.2 Keep local Docker evidence separate from production-like capacity,
  failover, restore, security, rate-limit, and WebSocket evidence.
- [ ] 4.3 Record the final #20 readiness decision only after every child meets
  its acceptance criteria.

## 5. Dev Container onboarding (#35–#45)

- [ ] 5.1 Collect independent reports for #36–#44 using the required environment,
  SHA, results, timings, sanitized findings, and conclusion format.
- [ ] 5.2 Reconcile duplicate findings and publish focused defect issues where
  needed.
- [ ] 5.3 Complete #45 only after all nine child reports are available and the
  documentation/readiness decision is recorded.

## 6. PR #73 implementation and verification

- [x] 6.1 Serialize concurrent Reactor unicast sink emissions in
  `LiveUpdateFanout.SubscriptionInvalidationChannel` without changing the
  public API or bounded pending semantics.
- [x] 6.2 Use unique revisions in the concurrent regression test and require all
  worker futures to complete without exceptions.
- [x] 6.3 Run focused repeated tests, the BFF suite, full JVM coverage, OpenSpec,
  workflow, Python typing, Compose, and diff checks.
- [x] 6.4 Record exact evidence and commit hashes in `docs/tasks/progress.md`.

## Completion rule

This alignment is complete when the umbrella OpenSpec validates, PR #73 has no
actionable unresolved review comments, hosted required checks pass, and all 26
issue bodies link to the same canonical change. The backlog issues themselves
remain open until their own implementation/evidence gates are satisfied.
