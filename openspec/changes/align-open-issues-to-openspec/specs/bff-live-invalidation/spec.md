# BFF live invalidation Specification

## Purpose

Keep bounded per-subscription invalidation delivery safe when multiple event
producers emit concurrently.

## ADDED Requirements

### Requirement: Concurrent producers are serialized at the unicast sink

The per-subscription invalidation channel SHALL serialize producer calls to its
Reactor unicast sink while preserving bounded pending admission and revocation
on overflow or failed delivery.

#### Scenario: Concurrent invalidations target one subscription

- **WHEN** multiple threads emit invalidations for the same subscribed group
- **THEN** no producer throws from the sink, pending capacity remains bounded,
  and the subscription is either retained or revoked according to the existing
  overflow rules

#### Scenario: The channel completes during emission

- **WHEN** revocation completes a channel while an emission is in progress
- **THEN** completion and emission are serialized and no producer observes an
  unchecked sink exception
