## ADDED Requirements

### Requirement: #108 Audit open Delivery cards

The coordinator SHALL maintain one active card per open issue with Status, Priority, Size, Workstream, matching native type and label, explicit scheduling and ownership once started.

#### Scenario: Volunteer intake
- **WHEN** a Ready issue is explicitly unscheduled and unassigned
- **THEN** the audit accepts those decisions

#### Scenario: Missing metadata
- **WHEN** hourly or manual verification finds missing fields
- **THEN** the read-only audit fails and reports issue numbers and fields
