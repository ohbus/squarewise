## Why

#86 and #92 did not automatically enter Project 4. Enabled native workflows
do not expose their filters via the GitHub CLI.

## What Changes

Reconcile open and completed Squarewise issues with the existing Project
using the GitHub CLI. Preserve assignments, fields and native relationships.

## Capabilities

### New Capabilities

- `project-lifecycle` — automatic intake and archival of completed issue cards.

## Impact

A trusted workflow needs a dedicated Project credential. No application changes.
