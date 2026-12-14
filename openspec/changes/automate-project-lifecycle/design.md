## #92

Run from master on issue intake, reopening, manual dispatch and an hourly
schedule. Read only Squarewise issues. Let Project 4 set Backlog for new
items and retain the existing close and reopen rules. Check current state
again before archival. Keep a dry run for local inspection.

## Risk, compatibility and rollback

Disable the reconciliation workflow to stop writes. Restore a card with
`gh project item-archive 4 --owner ohbus --id ITEM_ID --undo`.
Never export a developer's personal CLI login to Actions.
