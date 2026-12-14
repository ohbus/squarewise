## Decisions

## #33

GitHub owns identity and native relationships. Keep the registry and board until hosted acceptance. Publish only marked sections on trusted master merges. Block conflicting edits and preserve contributor notes. Backfill verified behavior when touched.

Render every requirement mapped to the issue. Treat CRLF and LF as equivalent
inside generated Markdown and preserve contributor text byte for byte. Reuse
the paginated response for open and closed issues and recheck a changed issue
immediately before writing.

## Risk, compatibility and rollback

- Do not change public REST, GraphQL, event, persistence, or deployment contracts unless this issue explicitly requires it.
- Keep local checks distinct from production-like evidence.
- Rollback is a scoped revert of the issue’s implementation and documentation changes; do not close or mark dependent issues complete.
