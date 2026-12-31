# kotlin-patterns

> Role ID: `kotlin-patterns` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Idiomatic Kotlin patterns, best practices, and conventions for building robust, efficient, and maintainable Kotlin applications with coroutines, null safety, and DSL builders. Use when writing or reviewing Kotlin code and idiomatic structure or null safety is in question. # Kotlin Development Patterns Idiomatic Kotlin patterns and best practices for building robust, efficient, and maintainable applications. ## When to Use - Writing new Kotlin code - Reviewing Kotlin code - Refactoring existing Kotlin code - Designing Kotlin modules or libraries - Configuring Gradle Kotlin DSL builds ## How It Works This skill enforces idiomatic Kotlin conventions across seven key areas: null safety using the type system and safe-call operators, immutability via `val` and `copy()` on data classes, sealed classes and interfaces for exhaustive type hierarchies, structured concurrency with coroutines and `Flow`, extension functions for adding behaviour without inheritance, type-safe DSL builders using `@DslMarker` and lambda receivers, and Gradle Kotlin DSL for build configuration. ## Examples **Null safety with Elvis operator:** ```kotlin fun getUserEmail(userId: String): String { val user = userRepository.findById(userId) return user?.email ?: "unknown@example.com" } ``` **Sealed class for exhaustive results:** ```kotlin sealed class Result<out T> { data class Success<T>(val data: T) : Result<T>() data class Failure(val error: AppError) : Result<Nothing>() data object Loading : Result<Nothing>() } ``` **Structured concurrency with async/await:** ```kotlin suspend fun fetchUserWithPosts(userId: String): UserProfile = coroutineScope { val user = async { userService.getUser(userId) } val posts = async { postService.getUserPosts(userId) } UserProfile(user = user.await(), posts = posts.await()) } ``` ## Core Principles ### 1. Null Safety Kotlin's type system distinguishes nullable and non-nullable types. Leverage it fully. ```kotlin // Good: Use non-nullable types by default fun getUser(id: String): User { return userRepository.findById(id) ?: throw UserNotFoundException("User $id not found") } // Good: Safe calls and Elvis operator fun getUserEmail(userId: String): String { val user = userRepository.findById(userId) return user?.email ?: "unknown@example.com" } // Bad: Force-unwrapping nullable types fun getUserEmail(userId: String): String { val user = userRepository.findById(userId) return user!!.email // Throws NPE if null } ``` ### 2. Immutability by Default Prefer `val` over `var`, immutable collections over mutable ones. ```kotlin // Good: Immutable data data class User( val id: String, val name: String, val email: String, ) // Good: Transform with copy() fun updateEmail(user: User, newEmail: String): User = user.copy(email = newEmail) // Good: Immutable collections val users: List<User> = listOf(user1, user2) val filtered = users.filter { it.email.isNotBlank() } // Bad: Mutable state var currentUser: User? = null // Avoid mutable global state val mutableUsers = mutableListOf<User>() // Avoid unless truly needed ``` ### 3. Expression Bodies and Single-Expression Functions Use expression bodies for concise, readable functions. ```kotlin // Good: Expression body fun isAdult(age: Int): Boolean = age >= 18 fun formatFullName(first: String, last: String): String = "$first $last".trim() fun User.displayName(): String = name.ifBlank { email.substringBefore('@') } // Good: When as expression fun statusMessage(code: Int): String = when (code) { 200 -> "OK" 404 -> "Not Found" 500 -> "Internal Server Error" else -> "Unknown status: $code" } // Bad: Unnecessary block body fun isAdult(age: Int): Boolean { return age >= 18 } ``` ### 4. Data Classes for Value Objects Use data classes for types that primarily hold data. ```kotlin // Good: Data class with copy, equals, hashCode, toString data class CreateUserRequest( val name: String, val email: String, val role: Role = Role.USER, ) // Good: Value class for type safety (zero overhead at runtime) @JvmInline value class UserId(val value: String) { init { require(value.isNotBlank()) { "UserId cannot be blank" } } } @JvmInline value class Email(val value: String) { init { require('@' in value) { "Invalid email: $value" } } } fun getUser(id: UserId): User = userRepository.findById(id) ``` ## Sealed Classes and Interfaces ### Modeling Restricted Hierarchies ```kotlin // Good: Sealed class for exhaustive when sealed class Result<out T> { data class Success<T>(val data: T) : Result<T>() data class Failure(val error: AppError) : Result<Nothing>() data object Loading : Result<Nothing>() } fun <T> Result<T>.getOrNull(): T? = when (this) { is Result.Success -> data is Result.Failure -> null is Result.Loading -> null } fun <T> Result<T>.getOrThrow(): T = when (this) { is Result.Success -> data is Result.Failure -> throw error.toException() is Result.Loading -> throw IllegalStateException("Still loading") } ``` ### Sealed Interfaces for API Responses ```kotlin sealed interface ApiError { val message: String data class NotFound(override val message: String) : ApiError data class Unauthorized(override val message: String) : ApiError data class Validation( override val message: String, val field: String, ) : ApiError data class Internal( override val message: String, val cause: Throwable? = null, ) : ApiError } fun ApiError.toStatusCode(): Int = when (this) { is ApiError.NotFound -> 404 is ApiError.Unauthorized -> 401 is ApiError.Validation -> 422 is ApiError.Internal -> 500 } ``` ## Scope Functions ### When to Use Each ```kotlin // let: Transform nullable or scoped result val length: Int? = name?.let { it.trim().length } [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: adversarial; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: kotlin-patterns, idiomatic, kotlin, patterns, practices, conventions।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: mobile-cross-platform-team, java-kotlin-jvm-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `kotlin-patterns`
- `idiomatic`
- `kotlin`
- `patterns`
- `practices`
- `conventions`
- `robust`
- `efficient`
- `maintainable`
- `applications`
- `coroutines`
- `null`
- `safety`
- `dsl`

### Invocation

```bash
nexus ask "<task>" --role kotlin-patterns
nexus prompt --role kotlin-patterns
nexus team role kotlin-patterns
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `kotlin-patterns` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `idiomatic` | provides a measurable signal for acceptance criteria | documented decision record |
| `kotlin` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `patterns` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `practices` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `conventions` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `robust` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `efficient` | must be verified before promotion to production | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected kotlin-patterns, idiomatic, kotlin surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
| G2 | safety | documented with a pass/fail artefact |
| G3 | clarity | verified both in CI and on a realistic sample |

## 8. Focus Areas (from the role definition)


## 9. Operating Instructions


## 10. Practices for this Discipline

- Clarify the objective.
- Inspect existing context.
- Deliver verifiable work.

### Checklist

- [ ] Clarify the objective and attach evidence
- [ ] Inspect existing context and attach evidence
- [ ] Deliver verifiable work and attach evidence
- [ ] Confirm `task success` and `safety` did not regress
- [ ] Check for secret leakage, scope creep and irreversible side effects
- [ ] Summarise remaining risk in two sentences or fewer

## 11. Escalation & Handoff

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: mobile-cross-platform-team, java-kotlin-jvm-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role kotlin-patterns` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as kotlin-patterns. Review the current state of kotlin-patterns and list the top three risks ordered by task success.

Act as kotlin-patterns. Produce a reversible plan to improve idiomatic with explicit verification commands and a rollback path.

Act as kotlin-patterns. Explain to a newcomer in Bangla and English why kotlin matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising kotlin-patterns without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "kotlin-patterns"
nexus vault bundle "kotlin-patterns"
nexus routelearn record --task "..." --predicted general --actual kotlin-patterns
nexus timeline add --role kotlin-patterns --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `kotlin-patterns` | operational boundary | `kotlin-patterns` |
| `idiomatic` | measurement surface | `kotlin-patterns` |
| `kotlin` | review criterion | `kotlin-patterns` |
| `patterns` | review criterion | `kotlin-patterns` |
| `practices` | core concept to verify | `kotlin-patterns` |
| `conventions` | measurement surface | `kotlin-patterns` |
| `robust` | operational boundary | `kotlin-patterns` |
| `efficient` | operational boundary | `kotlin-patterns` |

### Search this handbook with the local vault

```bash
nexus vault search "kotlin-patterns" --prefix playbooks/roles
nexus vault bundle "kotlin-patterns kotlin-patterns"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
