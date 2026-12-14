## ADDED Requirements

### Requirement: #92 Project 4 issue lifecycle

Reconciliation SHALL keep every open Squarewise issue in Project 4 and
archive only closed Done cards after 14 days.

#### Scenario: An issue is missing

- **WHEN** an open issue has no card
- **THEN** add it once and let the existing Backlog rule initialize it

#### Scenario: A completed card becomes eligible

- **WHEN** the issue has been closed for at least 14 days and is still Done
- **THEN** archive the card without deleting its metadata

#### Scenario: An archived issue reopens

- **WHEN** an open issue has an archived card
- **THEN** restore that card without changing its assignment or priority
