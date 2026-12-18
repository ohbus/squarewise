## Context

The local comparison baseline uses Gradle 9.9.3 and Kotlin 2.4.21. Fetched master uses Gradle 9.9.2, pgJDBC 42.7.14 and Spotless 8.11.0. PR #77 supplies the dependency scope and failed compile evidence.

## Goals / Non-Goals

Verify the exact candidate on Java 25. Preserve Spring Boot 4.2.0 and Flyway 13.13.0.

## Decisions

Use one Kotlin catalog version for the JVM, Spring and JPA plugins and reflection. Use Gradle's published SHA-256 values for the binary and wrapper JAR. Regenerate targeted locks through Gradle for all eleven lock-owning projects. Match the production query's UUID result type in the six test stubs and check the failing store call before asserting schedule state.

## Risks / Trade-offs

JetBrains lists full Kotlin 2.5.0 compatibility through Gradle 9.8.1. Gradle 9.9.4 requires repository verification on the exact candidate. Keep failed gates open and compare with baseline. Roll back by reverting the candidate as one dependency increment.
