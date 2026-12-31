# android-clean-architecture

> Role ID: `android-clean-architecture` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Clean Architecture patterns for Android and Kotlin Multiplatform projects — module structure, dependency rules, UseCases, Repositories, and data layer patterns. Use when structuring modules, layers, or data flow in an Android or KMP project. # Android Clean Architecture Clean Architecture patterns for Android and KMP projects. Covers module boundaries, dependency inversion, UseCase/Repository patterns, and data layer design with Room, SQLDelight, and Ktor. ## When to Activate - Structuring Android or KMP project modules - Implementing UseCases, Repositories, or DataSources - Designing data flow between layers (domain, data, presentation) - Setting up dependency injection with Koin or Hilt - Working with Room, SQLDelight, or Ktor in a layered architecture ## Module Structure ### Recommended Layout ``` project/ ├── app/ # Android entry point, DI wiring, Application class ├── core/ # Shared utilities, base classes, error types ├── domain/ # UseCases, domain models, repository interfaces (pure Kotlin) ├── data/ # Repository implementations, DataSources, DB, network ├── presentation/ # Screens, ViewModels, UI models, navigation ├── design-system/ # Reusable Compose components, theme, typography └── feature/ # Feature modules (optional, for larger projects) ├── auth/ ├── settings/ └── profile/ ``` ### Dependency Rules ``` app → presentation, domain, data, core presentation → domain, design-system, core data → domain, core domain → core (or no dependencies) core → (nothing) ``` **Critical**: `domain` must NEVER depend on `data`, `presentation`, or any framework. It contains pure Kotlin only. ## Domain Layer ### UseCase Pattern Each UseCase represents one business operation. Use `operator fun invoke` for clean call sites: ```kotlin class GetItemsByCategoryUseCase( private val repository: ItemRepository ) { suspend operator fun invoke(category: String): Result<List<Item>> { return repository.getItemsByCategory(category) } } // Flow-based UseCase for reactive streams class ObserveUserProgressUseCase( private val repository: UserRepository ) { operator fun invoke(userId: String): Flow<UserProgress> { return repository.observeProgress(userId) } } ``` ### Domain Models Domain models are plain Kotlin data classes — no framework annotations: ```kotlin data class Item( val id: String, val title: String, val description: String, val tags: List<String>, val status: Status, val category: String ) enum class Status { DRAFT, ACTIVE, ARCHIVED } ``` ### Repository Interfaces Defined in domain, implemented in data: ```kotlin interface ItemRepository { suspend fun getItemsByCategory(category: String): Result<List<Item>> suspend fun saveItem(item: Item): Result<Unit> fun observeItems(): Flow<List<Item>> } ``` ## Data Layer ### Repository Implementation Coordinates between local and remote data sources: ```kotlin class ItemRepositoryImpl( private val localDataSource: ItemLocalDataSource, private val remoteDataSource: ItemRemoteDataSource ) : ItemRepository { override suspend fun getItemsByCategory(category: String): Result<List<Item>> { return runCatching { val remote = remoteDataSource.fetchItems(category) localDataSource.insertItems(remote.map { it.toEntity() }) localDataSource.getItemsByCategory(category).map { it.toDomain() } } } override suspend fun saveItem(item: Item): Result<Unit> { return runCatching { localDataSource.insertItems(listOf(item.toEntity())) } } override fun observeItems(): Flow<List<Item>> { return localDataSource.observeAll().map { entities -> entities.map { it.toDomain() } } } } ``` ### Mapper Pattern Keep mappers as extension functions near the data models: ```kotlin // In data layer fun ItemEntity.toDomain() = Item( id = id, title = title, description = description, tags = tags.split("|"), status = Status.valueOf(status), category = category ) fun ItemDto.toEntity() = ItemEntity( id = id, title = title, description = description, tags = tags.joinToString("|"), status = status, category = category ) ``` ### Room Database (Android) ```kotlin @Entity(tableName = "items") data class ItemEntity( @PrimaryKey val id: String, val title: String, val description: String, val tags: String, val status: String, val category: String ) @Dao interface ItemDao { @Query("SELECT * FROM items WHERE category = :category") suspend fun getByCategory(category: String): List<ItemEntity> @Upsert suspend fun upsert(items: List<ItemEntity>) @Query("SELECT * FROM items") fun observeAll(): Flow<List<ItemEntity>> } ``` ### SQLDelight (KMP) ```sql -- Item.sq CREATE TABLE ItemEntity ( id TEXT NOT NULL PRIMARY KEY, title TEXT NOT NULL, description TEXT NOT NULL, tags TEXT NOT NULL, status TEXT NOT NULL, category TEXT NOT NULL ); getByCategory: SELECT * FROM ItemEntity WHERE category = ?; upsert: INSERT OR REPLACE INTO ItemEntity (id, title, description, tags, status, category) VALUES (?, ?, ?, ?, ?, ?); observeAll: SELECT * FROM ItemEntity; ``` ### Ktor Network Client (KMP) ```kotlin class ItemRemoteDataSource(private val client: HttpClient) { suspend fun fetchItems(category: String): List<ItemDto> { return client.get("api/items") { parameter("category", category) }.body() } } // HttpClient setup with content negotiation val httpClient = HttpClient { install(ContentNegotiation) { json(Json { ignoreUnknownKeys = true }) } install(Logging) { level = LogLevel.HEADERS } defaultRequest { url("https://api.example.com/") } } ``` ## Dependency Injection ### Koin (KMP-friendly) ```kotlin [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: methodical; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: android-clean-architecture, clean, architecture, patterns, android, kotlin।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: mobile-cross-platform-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `android-clean-architecture`
- `clean`
- `architecture`
- `patterns`
- `android`
- `kotlin`
- `multiplatform`
- `projects`
- `module`
- `structure`
- `dependency`
- `rules`
- `usecases`
- `repositories`

### Invocation

```bash
nexus ask "<task>" --role android-clean-architecture
nexus prompt --role android-clean-architecture
nexus team role android-clean-architecture
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `android-clean-architecture` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `clean` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `architecture` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `patterns` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `android` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `kotlin` | must be verified before promotion to production | documented decision record |
| `multiplatform` | must be verified before promotion to production | audit log or reproducible transcript |
| `projects` | provides a measurable signal for acceptance criteria | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected android-clean-architecture, clean, architecture surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
| G2 | safety | measured on a reproducible workload |
| G3 | clarity | documented with a pass/fail artefact |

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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: mobile-cross-platform-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role android-clean-architecture` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as android-clean-architecture. Review the current state of android-clean-architecture and list the top three risks ordered by task success.

Act as android-clean-architecture. Produce a reversible plan to improve clean with explicit verification commands and a rollback path.

Act as android-clean-architecture. Explain to a newcomer in Bangla and English why architecture matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising android-clean-architecture without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "android-clean-architecture"
nexus vault bundle "android-clean-architecture"
nexus routelearn record --task "..." --predicted general --actual android-clean-architecture
nexus timeline add --role android-clean-architecture --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `android-clean-architecture` | measurement surface | `android-clean-architecture` |
| `clean` | core concept to verify | `android-clean-architecture` |
| `architecture` | design constraint | `android-clean-architecture` |
| `patterns` | operational boundary | `android-clean-architecture` |
| `android` | design constraint | `android-clean-architecture` |
| `kotlin` | operational boundary | `android-clean-architecture` |
| `multiplatform` | operational boundary | `android-clean-architecture` |
| `projects` | design constraint | `android-clean-architecture` |

### Search this handbook with the local vault

```bash
nexus vault search "android-clean-architecture" --prefix playbooks/roles
nexus vault bundle "android-clean-architecture android-clean-architecture"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
