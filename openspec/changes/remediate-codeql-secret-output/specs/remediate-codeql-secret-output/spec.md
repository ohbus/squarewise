## ADDED Requirements

### Requirement: #106 Secure generated secret output

The generator MUST write generated `env`, `export`, and `json` values to an
owner-only file and MUST NOT write secret values to stdout.

#### Scenario: Generate a complete secret file

- **WHEN** an operator runs the generator with a supported format
- **THEN** the output file contains the required key set, has mode `0600`, and stdout contains only its path

#### Scenario: Reject an unusable output path

- **WHEN** the requested output path cannot be written
- **THEN** the command returns a non-zero status and reports only a non-secret error
