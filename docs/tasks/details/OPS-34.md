# OPS-34 Gradle and Kotlin dependency refresh

- Owner: coordinator
- Dependency: completed FND-01 scaffold
- Scope: [PR #77](https://github.com/ohbus/squarewise/pull/77) and [OpenSpec](../../../openspec/changes/upgrade-gradle-kotlin-toolchain/tasks.md)
- Owned paths: Gradle wrapper and catalog, project and settings lockfiles, recurring optional-outbox test, active toolchain docs, and task records.
- Coordinator handoff: README edits are limited to toolchain versions and the Expense Core test edit is limited to the optional-outbox fixture.

## Acceptance

Verify Gradle 9.9.4 and Kotlin 2.5.0 on Java 25, retain pgJDBC 42.7.15 and Spotless 8.12.0, and regenerate locks. Run the focused recurring test, full build with lint and coverage, Expense Core PostgreSQL integration, contracts, SBOM, whitespace checks, and hosted PR CI, JVM coverage, and Java/Kotlin CodeQL.

JetBrains lists [full compatibility through Gradle 9.8.1](https://kotlinlang.org/docs/whatsnew25.html#gradle). The exact pairing requires build and hosted verification.

## Implementation and verification

- Fetched `origin/master` at `c3aa95a4`. Preserved the original worktree with its local recurring controller edit. The comparison toolchain at `dbada79e` uses Gradle 9.9.3 and Kotlin 2.4.21. [PR #77's hosted failure](https://github.com/ohbus/squarewise/actions/runs/47782097760/job/146503569209) was in `compileTestKotlin`.
- Ran `openspec validate upgrade-gradle-kotlin-toolchain --strict` successfully before implementation. Both wrapper passes succeeded. Gradle's published distribution SHA-256 is `b2e9488498a2495d12f499d55c9a16fc48b1961ef051d384e13276e333de9f9b`. The regenerated wrapper JAR matched `621008afc4f5d59357fcf06ffa644dd5aade5e091bdc363742710445f73cdaf8` and was byte-identical to the checked-in JAR. `./gradlew --version` confirmed Gradle 9.9.4 and Java 25.0.5.0.3. Gradle embeds Kotlin 2.4.21 for its DSL.
- Regenerated all eleven project locks with the command below. All eleven dependency tasks succeeded with no unresolved entries. The settings lock had no changes.

  ```sh
  ./gradlew :app:accounts:dependencies :app:expense-core:dependencies \
    :app:notifications:dependencies :app:bff:dependencies :libs:db:dependencies \
    :libs:security:dependencies :libs:observability:dependencies :libs:test-support:dependencies \
    :libs:errors:dependencies :libs:ids:dependencies :tools:benchmarks:jmh:dependencies \
    --update-locks 'org.jetbrains.kotlin:*,org.postgresql:postgresql'
  ```

- Ran each app's `dependencyInsight --configuration kotlinCompilerClasspath --dependency kotlin-compiler-embeddable` and `dependencyInsight --configuration runtimeClasspath --dependency org.jetbrains.kotlin`. All four compile with Kotlin 2.5.0 and resolve reflection and stdlib to 2.5.0 at runtime. The Kotlin 2.4.0 artifacts appear in `kotlinAbiValidationCompatClasspath`. The 1.6.10 reflection artifacts are transitive tooling inputs on `kotlinAbiValidationCompatClasspath`, `kotlinBuildToolsApiClasspath`, `kotlinCompilerClasspath`, and `kotlinKlibCommonizerClasspath` where no app reflection dependency aligns them.
- Ran `dependencyInsight --configuration runtimeClasspath --dependency org.postgresql:postgresql` in Accounts, Expense Core and Notifications and the equivalent `testRuntimeClasspath` report in `libs:db`. All four select pgJDBC 42.7.15.
- `./gradlew :app:expense-core:test --tests '*RecurringExpenseOptionalOutboxTest' --rerun-tasks --no-build-cache` passed seven tests with zero skips, failures or errors. All six stubs match the UUID query result type. The failing store fixture asserts that the schedule is active at invocation and subsequently paused with its due date intact.
- `./gradlew build spotlessCheck jacocoTestReport` passed (78 actionable tasks) without lock-writing flags. Verified all four `app/*/build/libs/squarewise-*-0.1.0-SNAPSHOT.jar` boot JARs. Kotlin 2.5.0 reports unused return value warnings in existing Accounts, BFF and Expense Core code, including one controller test. These are non-blocking and remain visible.
- `make contracts sbom-validate` and `git diff --check` passed.
- Ran the Expense Core PostgreSQL job command locally without Build Scan publication: `./gradlew :app:expense-core:test --tests '*Postgres*' --rerun-tasks --no-daemon`. With `SQUAREWISE_POSTGRES_TESTS=true` and an isolated PostgreSQL 17 container, all five suites passed with zero skips, failures or errors. Flyway validated and applied the Expense Core baseline.
- [Draft PR #78](https://github.com/ohbus/squarewise/pull/78) runs hosted gates on final candidate `96d8b60f2d`. Follow [PR CI](https://github.com/ohbus/squarewise/actions/runs/49255972841), [JVM coverage](https://github.com/ohbus/squarewise/actions/runs/49255972749), and [CodeQL](https://github.com/ohbus/squarewise/actions/runs/49255972748).

## Hosted CodeQL blocker

The [exact master baseline](https://github.com/ohbus/squarewise/actions/runs/48568791397/job/149231089760) passed Java/Kotlin analysis with CodeQL CLI 2.27.6. On the candidate, [the same CLI rejects Kotlin 2.5.0](https://github.com/ohbus/squarewise/actions/runs/48577987203/job/149263590296) in `:libs:errors:compileKotlin` with `Kotlin version 2.5.0 is too recent. CodeQL currently supports versions below 2.4.30`.

[Upstream extractor work](https://github.com/github/codeql/commit/a6abf60ad72b58ed534f1dfc31044316bd2c785e) is present in source, but [PR #23402](https://github.com/github/codeql/pull/23402) later rolled back the public Kotlin 2.5.0 support claims from [PR #23328](https://github.com/github/codeql/pull/23328). The maintainer initially expected support from CodeQL 2.27.8 in [issue comment 7416612666](https://github.com/github/codeql/issues/23167#issuecomment-7416612666), then [re-opened the issue](https://github.com/github/codeql/issues/23167#issuecomment-7524210437) after compiler changes caused shipping problems. As of December 14, 2026, the latest [published CLI](https://github.com/github/codeql-cli-binaries/releases/tag/v2.27.6) is 2.27.6, and action v4.39.6 still uses that bundle. Updating PR #78 to v4.39.6 and the master-pinned action commit was validated by `make workflow-validate`, but [CodeQL run 49255972748](https://github.com/ohbus/squarewise/actions/runs/49255972748) still rejects Kotlin 2.5.0 with the same extractor error. A probe using the latest available [nightly CLI 2.27.7](https://github.com/dsp-testing/codeql-cli-nightlies/releases/tag/codeql-bundle-20261214) also failed in [run 49257485628](https://github.com/ohbus/squarewise/actions/runs/49257485628), so the prerelease does not resolve the compatibility gap. A separate [no-build JVM probe](https://github.com/ohbus/squarewise/actions/runs/49258493559) completed, but CodeQL reported only 42% call-target resolution and 41% known-expression types against 85% thresholds; it is rejected because it weakens the intended JVM analysis. OPS-34 stays blocked until a released extractor supports Kotlin 2.5.0 and Java/Kotlin analysis succeeds on the candidate. Keep the existing CodeQL gate and exact dependency pins.

Hosted JVM coverage and the [Expense Core PostgreSQL integration step](https://github.com/ohbus/squarewise/actions/runs/48577987098/job/149263885958) passed on `26b801e0`. The initial Notifications and SonarQube jobs failed while resolving the Kotlin Gradle plugin BOM from Maven Central (HTTP 429). Both jobs passed on the [master baseline](https://github.com/ohbus/squarewise/actions/runs/48568791455), and the candidate BOM resolved locally, including an independent HTTP 200 probe.
The [failed-job rerun](https://github.com/ohbus/squarewise/actions/runs/48577987098/attempts/2) passed both Notifications and SonarQube on the same candidate SHA.
PR CI concluded successfully on attempt 2, including [Required CI](https://github.com/ohbus/squarewise/actions/runs/48577987098/job/149277626483). Java/Kotlin CodeQL is the remaining acceptance blocker.
