# adopt-github-openspec-delivery Specification

## Purpose
Establish GitHub Issues, Project #4 (`Squarewise Delivery`), and OpenSpec synchronization as the authoritative delivery workflow.

## Requirements

### Requirement: #33 Establish GitHub-native delivery management

Reviewers SHALL require verified evidence before closing #33.

#### Scenario: Establish GitHub-native delivery management

- **WHEN** a contributor submits results for #33
- **THEN** all of the following checks pass
  - GitHub owns live status, assignment, priority, iteration, milestone, blockers, and scheduling.
  - Three active-work epics and the pre-existing ten non-complete tasks are represented without importing completed history.
  - Issue forms apply the label taxonomy and include a maintainer task form.
  - One stable CI result can be required by the default-branch ruleset.
  - Repository guidance assigns one authority per concern with automation limited to generated content and Project lifecycle transitions.
  - Hosted configuration evidence and any administrative limitations are recorded.
  - Use Start Here, Delivery, My Work and Maintainer views on Project 4. Archive completed items after 14 days.
  - Validate and preview generated sections read-only on PRs. Publish after trusted merges, preserving notes and detecting edits by digest.
  - Verify one approval, resolved conversations, PR-only bypass, Required CI, CodeQL and approved fork evidence.
  - Exercise triage through archive on a test issue before freezing the legacy records.

#### Scenario: Another commit follows a clean review

- **WHEN** a pull request is opened or updated
- **THEN** Required CI SHALL reject missing or stale evidence of a Ponytail review with a Ship verdict and zero comments for the current head
