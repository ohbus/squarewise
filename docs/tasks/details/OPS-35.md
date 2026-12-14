# OPS-35 Gradle dependency refresh with Kotlin 2.4.21

- Owner: coordinator
- Dependency: completed FND-01 scaffold
- Scope: narrow dependency increment from [PR #77](https://github.com/ohbus/squarewise/pull/77) and [PR #78](https://github.com/ohbus/squarewise/pull/78)
- Owned paths: wrapper, catalog, generated Gradle locks, README toolchain references, technology decision and task records
- Coordinator handoff: README edits are limited to toolchain versions.

## Acceptance

Gradle 9.9.4, pgJDBC 42.7.15 and Spotless 8.12.0 pass the locked Java 25 build, PostgreSQL integration with Flyway 13.13.0, contracts, SBOM, PR CI, JVM coverage and Java/Kotlin CodeQL with Kotlin 2.4.21.

## Verification record

- Master baseline: `c3aa95a4`. Worktree: `deps/gradle-994-kotlin-2421`.
- Ran the wrapper task twice with the published distribution SHA-256 `b2e9488498a2495d12f499d55c9a16fc48b1961ef051d384e13276e333de9f9b`. The wrapper JAR matched `621008afc4f5d59357fcf06ffa644dd5aade5e091bdc363742710445f73cdaf8`. `./gradlew --version` confirmed Gradle 9.9.4 and Java 25.0.5.0.3.
- Ran `:dependencies --update-locks 'org.postgresql:postgresql'` explicitly for all four apps, six libraries and JMH. All eleven tasks passed. Only Accounts, Expense Core, Notifications, and `libs:db` locks changed. The settings lock and Kotlin lock entries matched master.
- Strict OpenSpec validation, `make contracts sbom-validate`, and `git diff --check` passed before committing the candidate.

[PR #79](https://github.com/ohbus/squarewise/pull/79) merged as 60b1f45f.
Its Java 25 report covers four boot JARs and five PostgreSQL tests. Required
CI (48589355471), coverage (48589355432) and CodeQL (48589355420) passed.
The separate Kotlin 2.5.0 draft #78 remains outside OPS-35.
