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
