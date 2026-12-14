## Decisions

## #34

### Owned paths

- `AGENTS.md`
- `CONTRIBUTING.md`
- `docs/tasks/README.md`
- `docs/tasks/details/DOC-28.md`
- `docs/tasks/github-project-setup.md`
- `docs/tasks/registry.yaml`
- `docs/tasks/progress.md`
- `openspec/changes/align-open-issues-to-openspec/`

## Risk, compatibility and rollback

- Do not change public REST, GraphQL, event, persistence, or deployment contracts unless this issue explicitly requires it.
- Keep local checks distinct from production-like evidence.
- Rollback is a scoped revert of the issue’s implementation and documentation changes; do not close or mark dependent issues complete.
