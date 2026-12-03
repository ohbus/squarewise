# Production readiness Specification

## Purpose

Make production readiness a reviewed evidence gate rather than a source-level
or local-only claim.

## ADDED Requirements

### Requirement: Release gates require executable evidence

Release promotion SHALL require reviewed restore, migration, dependency-loss,
security, rate-limit, capacity, failover, rollback, and protocol evidence at the
declared scope.

#### Scenario: Critical evidence is missing

- **WHEN** a release gate lacks required evidence
- **THEN** promotion fails and the readiness epic remains incomplete

### Requirement: Local and production-like evidence are distinct

Local Docker checks SHALL NOT be presented as production-like capacity,
failover, restore, or security proof.

#### Scenario: Readiness is reviewed

- **WHEN** the final readiness decision is published
- **THEN** each result identifies its environment, tested SHA, thresholds, and
  limitations
