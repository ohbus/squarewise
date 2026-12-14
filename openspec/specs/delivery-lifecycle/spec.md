# delivery-lifecycle Specification

## Purpose
Define the end-to-end OpenSpec and GitHub Project contribution lifecycle verification requirements before retiring legacy execution tracking.

## Requirements

### Requirement: #86 Verified delivery lifecycle

The coordinator SHALL retain the fallback until a test issue demonstrates
automatic intake, review, publication, completion, reopening from Done to
Ready with readiness review, and archival.

#### Scenario: An accepted change is archived

- **WHEN** a reviewed archive lands on master
- **THEN** the issue references the archive and retains contributor notes
- **AND** synchronization leaves issue state unchanged
