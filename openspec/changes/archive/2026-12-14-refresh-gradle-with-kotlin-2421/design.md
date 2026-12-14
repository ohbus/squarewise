## Decisions

Start from master. Generate the wrapper with the published distribution checksum and check the wrapper JAR against Gradle's published checksum. Refresh pgJDBC locks with Gradle. Keep Kotlin JVM, Spring and JPA plugin and runtime pins aligned at 2.4.21. Keep application and test sources, Spring Boot, and Flyway on the master baseline.

## Verification

Run the Java 25 build, test, Spotless, JaCoCo and packaging checks, PostgreSQL integration, contracts and SBOM. Require hosted PR CI, JVM coverage and Java/Kotlin CodeQL on the candidate.
