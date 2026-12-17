## Why

CodeQL alerts #2–#4 identify generated secret values being written to stdout.

## What Changes

- Track #106, the secure secret-file output remediation.
- Preserve env, export, and json serialization while moving values to an ignored `0600` file.

## Capabilities

### New Capabilities

- `remediate-codeql-secret-output` — secure generated-secret file output.

## Impact

The generator's stdout contract changes from secret values to the generated file path. No application, REST, GraphQL, event, or persistence contract changes.
