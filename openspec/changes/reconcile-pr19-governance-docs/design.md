# Design

## Context

Issue #34 is a post-PR-19 governance documentation follow-up. The repository
is migrating mutable execution state to GitHub Issues and the Squarewise
Delivery project while retaining repository documents for durable
specifications, acceptance criteria, validation commands, and evidence. The
registry currently records the cutover as pending, so the documents must state
both the current fallback behavior and the post-cutover authority without
introducing a new local task ID.

## Goals / Non-Goals

**Goals:**

- Make Issue #34 the issue identity and task pointer for this work. Its live
  execution authority follows execution_tracking.cutover_status: the registry
  and board remain authoritative while cutover is pending, and Issue #34 plus
  the linked project become authoritative after cutover.
- Use this OpenSpec change as the durable proposal, design, and task checklist.
- Make every owned governance document agree on authority, migration mapping,
  coordinator handoff, milestone assignment, and pre-cutover registration.
- Preserve traceability to PR #19 review threads and record reproducible
  validation evidence.

**Non-Goals:**

- No application or infrastructure implementation changes.
- No new local task identifier or two-way issue/document synchronization.
- No change to GitHub Project administration beyond documenting the required
  workflow.
- No closure claim until the issue acceptance criteria, review-thread replies,
  and validation evidence are complete.

## Decisions

1. OpenSpec is the durable planning format. The proposal, design, and
   checklist in this change define the work. Issue #34 is the issue identity;
   live status, assignment, priority, blockers, and closure follow the
   registry/board fallback until cutover, then move to Issue #34 and its linked
   project.
2. No capability delta is created. The work changes documentation and
   tracking behavior only, so .openspec.yaml uses skip_specs: true rather
   than inventing a runtime requirement.
3. Existing authoritative paths remain authoritative. The task detail and
   registry retain durable acceptance and migration evidence, while the
   registry/board or, after cutover, Issue #34/project own mutable execution
   state.
4. Review evidence is explicit. Each corrected PR #19 thread receives a
   reply naming the exact file and validation evidence; unresolved findings
   block completion.

## Risks / Trade-offs

- [Risk] Cutover status may change while this work is in progress.
  → Keep both fallback and post-cutover rules explicit and verify the registry
  before editing authority language.
- [Risk] A documentation correction can be marked complete without evidence.
  → Require the declared validation commands and progress-ledger entry before
  completing the final task.
- [Risk] Review-thread URLs and line numbers can become stale after edits.
  → Reply with stable file paths, current sections, commit hashes, and the
  exact validation result.

## Migration Plan

1. Complete the OpenSpec artifacts and use the checklist as the implementation
   boundary.
2. Apply the document corrections in one focused branch and record evidence.
3. Reply to and resolve the matching PR #19 review threads.
4. Validate the change and repository documentation gates.
5. Archive this OpenSpec change after Issue #34 acceptance is complete.

