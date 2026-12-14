# Proposal

## Why

The open GitHub backlog contains epics, delivery work, production-readiness
gates, error-contract rollout tasks, and Dev Container reports. Their acceptance
criteria are useful but are not represented by one validated OpenSpec change.
PR #73 currently contains the Issue #34 governance slice and must become the
reviewable entry point for the complete alignment.

## What Changes

- Consolidate the Issue #34 governance proposal into this umbrella change.
- Map every open issue #20–#45 to one capability and task section.
- Preserve existing GitHub dependencies, labels, milestones, assignees, and
  issue acceptance criteria while adding canonical OpenSpec links.
- Normalize each aligned issue body into a self-contained OpenSpec execution
  projection while retaining task-detail authority for issue-specific durable
  requirements until the linked OpenSpec has verified acceptance parity.
- Harden concurrent per-subscription invalidation emission in the BFF and keep
  a deterministic regression test for the original CI failure.
- Record validation and hosted-check evidence without closing backlog issues or
  claiming production readiness.

## Capabilities

### New Capabilities

- Delivery governance and issue-to-spec traceability.
- CI scope selection and required-check delivery evidence.
- Six-digit error contract rollout and compatibility proof.
- Production-readiness evidence gates.
- Cross-platform Dev Container onboarding evidence.

### Modified Capabilities

- BFF live invalidation fanout producer safety.

## Impact

The documentation changes affect OpenSpec, issue-tracking guidance, and the
progress ledger. The code change is limited to the private BFF fanout channel;
public APIs, GraphQL payloads, event contracts, persistence, and deployment
topology remain unchanged.
