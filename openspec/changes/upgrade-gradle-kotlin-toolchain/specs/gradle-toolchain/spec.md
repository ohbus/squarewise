## ADDED Requirements

### Requirement: Aligned and verified JVM toolchain
The build SHALL use Gradle 9.9.4 with published wrapper checksums, Kotlin 2.5.0 for the JVM, Spring and JPA plugins and app runtime, and Java 25. pgJDBC SHALL resolve to 42.7.15 in every consuming module and Spotless SHALL remain at 8.12.0.

#### Scenario: Locked JVM build
- **WHEN** a clean checkout runs the wrapper and build on Java 25
- **THEN** the checked-in locks resolve without rewriting and all four boot JARs build

### Requirement: Regression and delivery verification
The exact candidate SHALL pass the recurring-expense regression, PostgreSQL integration with the existing Flyway baseline, contract and SBOM checks, hosted PR CI, JVM coverage and Java/Kotlin CodeQL before it is ready.

#### Scenario: Store failure without outbox
- **WHEN** the UUID participant query succeeds and creating the expense throws
- **THEN** the test confirms the store call occurred and the schedule pauses without advancing
