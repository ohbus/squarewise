# gradle-toolchain Specification

## Purpose
Keep the locked Java 25 build compatible with hosted Kotlin analysis.

## Requirements

### Requirement: Verified dependency refresh with supported Kotlin
The Gradle wrapper SHALL use version 9.9.4 and the published distribution checksum. Project dependencies SHALL retain Kotlin 2.4.21 and resolve pgJDBC 42.7.15 where required, with Spotless 8.12.0.

#### Scenario: Locked build and hosted verification
- **WHEN** the candidate builds on Java 25
- **THEN** the locked build produces four boot JARs and passes application tests, PostgreSQL integration, formatting, coverage and Java/Kotlin CodeQL
