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

## Transfer after #74

Sections 2–5 continue in the focused changes for #20–#45. Original proposals
are retained in transferred/ for historical review. Only verified BFF behavior
is published by this archive. No backlog implementation is marked complete.
