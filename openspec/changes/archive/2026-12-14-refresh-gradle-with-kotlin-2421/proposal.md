## Why

Deliver the Gradle, pgJDBC, and Spotless updates from PRs #77 and #78 independently of the Kotlin 2.5.0 upgrade. CodeQL CLI 2.27.6 rejects Kotlin 2.5.0.

## What Changes

Use Gradle 9.9.4, pgJDBC 42.7.15 and Spotless 8.12.0. Keep Kotlin 2.4.21 and Java 25.

## Capabilities

### New Capabilities

- `gradle-toolchain`: Verify the refreshed, locked build toolchain.

### Modified Capabilities

None.

## Impact

Gradle wrapper, catalog, dependency locks and active version references.
