# DOC-28 - Establish GitHub-native delivery management

## Objective

Make GitHub Issues and the `Squarewise Delivery` project the authoritative
source for mutable execution state while retaining repository documents for
durable task specifications, acceptance criteria, validation, and evidence.

## Dependencies

- `DOC-27` - OSS community health and reporting policies
- `DOC-08` - documentation gate and registry validation

## Owned paths

- `.github/`
- `tools/ci/required_ci_gate.py`
- `tests/tools/test_required_ci_gate.py`
- `AGENTS.md`
- `CONTRIBUTING.md`
- `docs/working-agreement.md`
- `docs/operations/ci.md`
- `docs/tasks/README.md`
- `docs/tasks/github-project-setup.md`
- `docs/tasks/registry.yaml`
- `docs/tasks/board.md`
- `docs/tasks/progress.md`
- `docs/tasks/details/DOC-28.md`

## Acceptance criteria

1. GitHub Issues and the linked `Squarewise Delivery` project own live status,
   assignment, priority, iteration, milestone, blockers, and scheduling.
2. The project uses Backlog, Ready, In progress, In review, and Done without
   enforced WIP limits; its delivery board uses Status columns and a
   multi-select Workstream field.
3. Three active-work epics, the ten tasks incomplete at migration start, and
   DOC-28 are created as linked GitHub issues without importing the 251
   completed tasks.
4. Issue forms apply the repository label taxonomy and provide a maintainer task
   form for objective, dependencies, owned paths, acceptance, and validation.
5. Dependabot monitors Gradle, GitHub Actions, the root uv project, the
   standalone OIDC fixture's pip manifest, and Dockerfiles on one bounded
   weekly schedule.
6. One stable required CI result aggregates selected verification jobs, and the
   default-branch ruleset requires it together with reviewed, resolved PRs.
7. Repository guidance names one authority per concern and preserves durable
   task specifications and evidence without a bidirectional synchronization bot.

## Validation commands

```text
uv run --frozen --no-build python tools/contracts/validate.py
uv run --frozen --no-build python tools/contracts/validate_public_surface.py
uv run --frozen --no-build yamllint -d "{extends: relaxed, rules: {truthy: disable, line-length: disable}}" .github
make workflow-validate
make python-typecheck
uv run --frozen --no-build python -m unittest tests.tools.test_required_ci_gate
git diff --check
```

## Implementation notes and limitations

- The existing registry remains the durable specification and historical
  evidence index during cutover. Mutable fields on migrated tasks are snapshots,
  not a second execution authority.
- GitHub administration capabilities exposed to this session do not include
  creating Projects, labels, milestones, or editing repository rulesets. Those
  hosted settings require an authenticated administrative client if the GitHub
  connector cannot perform them.
- No completed historical task is recreated as a closed issue.
- Hosted Project, label, milestone, native relationship, repository-setting,
  and ruleset steps are specified in `docs/tasks/github-project-setup.md`.
- GitHub epics #20-#22 and task issues #23-#33 are created. Body links carry
  hierarchy and blocking semantics until the owner converts them into native
  relationships.
- The public `Squarewise Delivery` project exists at
  `https://github.com/users/ohbus/projects/4`; its fields, views, workflows, and
  item migration remain part of the hosted setup.
- Local task IDs are deprecated migration aliases. New work uses GitHub issue
  numbers and issue bodies. The live Project supports a multi-select Workstream
  field, superseding the earlier label-only fallback.
- Native parent/sub-issue relationships are verified for all eleven migrated
  tasks: epics #20, #21, and #22 report 4, 5, and 2 children respectively.
  Redundant body checklists and `Parent epic` lines were removed.
- The live Delivery board groups by Workstream. Blocked work uses native
  blocked-by relationships or a `blocked` label instead of a Waiting status.
- A Backlog table is the Jira-style overview for Backlog and Ready work, grouped
  by Workstream and retaining native parent/sub-issue hierarchy.
- Dependabot's Docker updater is retained as best-effort coverage for direct
  Dockerfile references. The repository's authoritative image tags remain
  centralized in `infra/versions.env.example`; Dockerfile `ARG` references and
  Compose environment indirection are not updated by Dependabot, so
  `make sbom-validate` remains the local container-version drift guard.
- Repository milestone #1 (`Production readiness`) is assigned to epics #20/#21
  and release-gated children #23-#26/#28-#31. The owner reports all configured
  Project workflows active; public project data does not expose their settings.
- GitHub's public dependency API verifies #23 blocks #24/#25/#26 and the rollout
  dependency chain is #28 → #29 → #30 → #31 → #32.
- Local contract and public-surface validation, GitHub YAML lint, workflow
  validation, Python type checking, three aggregate-gate unit tests, and
  whitespace validation pass. Hosted `Required CI` evidence awaits this commit.

## Ownership handoff

DOC-28 coordinates the stable required-check addition with active tasks OPS-32
and AUTH-09, which already own the reusable workflow. The change is limited to
one aggregate job and its typed validator; their changed-scope and E2E selection
behavior remains owned by those tasks.

## Reconciliation before cutover

The coordinator exported issue bodies, metadata, native relationships, Project
items, fields, views and master rules outside the repository before mutation.
The 15 unfinished entries at 6b441a81 reconcile as follows.

| Legacy entries | Disposition |
| --- | --- |
| OPS-20, OPS-22, QA-08, AUTH-09 | #23–26 respectively, under #20. #23 blocks #24–26. |
| OPS-32 | #27 under #22. Existing selective runs alone do not satisfy every gate. |
| ERRC-26, ERRC-28 through ERRC-31 | #28–32 in order under #21 |
| DOC-28 | #33 and #34. Keep fallback until hosted acceptance. |
| DOC-29 | AGPL detected after #58. Keep open for ownership confirmation and About review. |
| QA-11 | Coverage merged in #57 (2d39f21d), internal publication verified on #79. Keep open for fork artifact and upload-skip evidence. |
| OPS-33 | CodeQL landed in #55 with follow-up #59. Retain the approved fork evidence requirement under #33. |
| OPS-35 | #79 verified and archived. Draft #78 is a separate Kotlin upgrade. |

All nine #74 review threads were resolved at inspection. Preserve task-detail
authority until every criterion is represented, including #24 target proof and
#32 future major-version product approval. The approved projection workflow
supersedes the original prohibition on synchronization for generated issue
sections only. OpenSpec publishes to GitHub in one direction. Issue edits never
update specifications. Assignment, relationships and scheduling remain GitHub-native.

## Cutover completion

- PR #89 (`cc1aa557`) landed per-head Ponytail review enforcement and multi-requirement / CRLF issue projection fixes.
- Test issue `#86` (`verify-delivery-lifecycle`) verified Project #4 `Item closed` -> `Done` and `Item reopened` -> `Ready` transitions, archived via PR #90 (`4019c240`), refreshed its body with the archived link while preserving `## Contributor notes`, and passed repeat-sync idempotency (`openspec-publish.yml` run `49296690296`).
- All 11 built-in Project #4 workflows (including `Auto-add to project` and `Auto-archive items` for 14-day archival) are confirmed enabled via GraphQL.
- `execution_tracking.cutover_status` is set to `complete` and legacy tracking documents (`registry.yaml`, `board.md`, `details/`, `progress.md`) are frozen as historical records.
