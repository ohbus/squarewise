# CI delivery Specification

## Purpose

Preserve selective PR verification, complete master verification, and one stable
required result.

## ADDED Requirements

### Requirement: Required CI reflects selected verification

The delivery workflow SHALL fail the stable Required CI result for selected
verification failures, missing outcomes, cancellation, or timeout, while
intentional unselected E2E streams remain neutral.

#### Scenario: Changed-scope PR succeeds

- **WHEN** selected modules and E2E streams pass
- **THEN** Required CI succeeds without claiming unselected streams ran

#### Scenario: Selected verification fails

- **WHEN** a selected matrix or E2E stream fails
- **THEN** Required CI fails and exposes the failing evidence
