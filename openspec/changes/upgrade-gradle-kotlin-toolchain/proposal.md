## Why

PR #77 refreshes the build dependencies but Kotlin 2.5.0 fails compilation of the recurring-expense test's generic Mockito matchers. Validate the refreshed dependencies together before integration.

## What Changes

- Upgrade to Gradle 9.9.4 and Kotlin 2.5.0 on Java 25.
- Carry forward pgJDBC 42.7.15 and Spotless 8.12.0 from PR #77.
- Regenerate locks and repair the recurring-expense test fixture.

## Capabilities

### New Capabilities

- `gradle-toolchain`: Verified wrapper, aligned Kotlin versions, and reproducible dependency resolution.

### Modified Capabilities

None.

## Impact

Gradle wrapper and catalog, JVM dependency locks, Expense Core test fixtures, and build documentation.
