# java-coding-standards

> Role ID: `java-coding-standards` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Java coding standards for Spring Boot and Quarkus services: naming, immutability, Optional usage, streams, exceptions, generics, CDI, reactive patterns, and project layout. Automatically applies framework-specific conventions. Use when writing or reviewing Java in a Spring Boot or Quarkus service. # Java Coding Standards Standards for readable, maintainable Java (17+) code in Spring Boot and Quarkus services. ## When to Use - Writing or reviewing Java code in Spring Boot or Quarkus projects - Enforcing naming, immutability, or exception handling conventions - Working with records, sealed classes, or pattern matching (Java 17+) - Reviewing use of Optional, streams, or generics - Structuring packages and project layout - **[QUARKUS]**: Working with CDI scopes, Panache entities, or reactive pipelines ## How It Works ### Framework Detection Before applying standards, determine the framework from the build file: - Build file contains `quarkus` → apply **[QUARKUS]** conventions - Build file contains `spring-boot` → apply **[SPRING]** conventions - Neither detected → apply shared conventions only ## Core Principles - Prefer clarity over cleverness - Immutable by default; minimize shared mutable state - Fail fast with meaningful exceptions - Consistent naming and package structure - **[QUARKUS]**: Favor build-time over runtime processing; avoid runtime reflection where possible ## Examples The sections below show concrete Spring Boot, Quarkus, and shared Java examples for naming, immutability, dependency injection, reactive code, exceptions, project layout, logging, configuration, and tests. ## Naming ```java // PASS: Classes/Records: PascalCase public class MarketService {} public record Money(BigDecimal amount, Currency currency) {} // PASS: Methods/fields: camelCase private final MarketRepository marketRepository; public Market findBySlug(String slug) {} // PASS: Constants: UPPER_SNAKE_CASE private static final int MAX_PAGE_SIZE = 100; // PASS: [QUARKUS] JAX-RS resources named as *Resource, not *Controller public class MarketResource {} // PASS: [SPRING] REST controllers named as *Controller public class MarketController {} ``` ## Immutability ```java // PASS: Favor records and final fields public record MarketDto(Long id, String name, MarketStatus status) {} public class Market { private final Long id; private final String name; // getters only, no setters } // PASS: [QUARKUS] Panache active-record entities use public fields (Quarkus convention) @Entity public class Market extends PanacheEntity { public String name; public MarketStatus status; // Panache generates accessors at build time; public fields are idiomatic here } // PASS: [QUARKUS] Panache MongoDB entities @MongoEntity(collection = "markets") public class Market extends PanacheMongoEntity { public String name; public MarketStatus status; } ``` ## Optional Usage ```java // PASS: Return Optional from find* methods // [SPRING] Optional<Market> market = marketRepository.findBySlug(slug); // [QUARKUS] Panache Optional<Market> market = Market.find("slug", slug).firstResultOptional(); // PASS: Map/flatMap instead of get() return market .map(MarketResponse::from) .orElseThrow(() -> new EntityNotFoundException("Market not found")); ``` ## Streams Best Practices ```java // PASS: Use streams for transformations, keep pipelines short List<String> names = markets.stream() .map(Market::name) .filter(Objects::nonNull) .toList(); // FAIL: Avoid complex nested streams; prefer loops for clarity ``` ## Dependency Injection ```java // PASS: [SPRING] Constructor injection (preferred over @Autowired on fields) @Service public class MarketService { private final MarketRepository marketRepository; public MarketService(MarketRepository marketRepository) { this.marketRepository = marketRepository; } } // PASS: [QUARKUS] Constructor injection @ApplicationScoped public class MarketService { private final MarketRepository marketRepository; @Inject public MarketService(MarketRepository marketRepository) { this.marketRepository = marketRepository; } } // PASS: [QUARKUS] Package-private field injection (acceptable in Quarkus — avoids proxy issues) @ApplicationScoped public class MarketService { @Inject MarketRepository marketRepository; } // FAIL: [SPRING] Field injection with @Autowired @Autowired private MarketRepository marketRepository; // use constructor injection // FAIL: [QUARKUS] @Singleton when interception or lazy init is needed @Singleton // non-proxyable — use @ApplicationScoped instead public class MarketService {} ``` ## Reactive Patterns [QUARKUS] ```java // PASS: Return Uni/Multi from reactive endpoints @GET @Path("/{slug}") public Uni<Market> findBySlug(@PathParam("slug") String slug) { return Market.find("slug", slug) .<Market>firstResult() .onItem().ifNull().failWith(() -> new MarketNotFoundException(slug)); } // PASS: Non-blocking pipeline composition public Uni<OrderConfirmation> placeOrder(OrderRequest req) { return validateOrder(req) .chain(valid -> persistOrder(valid)) .chain(order -> notifyFulfillment(order)); } // FAIL: Blocking call inside a Uni/Multi pipeline public Uni<Market> find(String slug) { Market m = Market.find("slug", slug).firstResult(); // BLOCKING — breaks event loop return Uni.createFrom().item(m); } // FAIL: Subscribing more than once to a shared Uni Uni<Market> shared = fetchMarket(slug); shared.subscribe().with(m -> log(m)); shared.subscribe().with(m -> cache(m)); // double subscribe — use Uni.memoize() ``` ## Exceptions - Use unchecked exceptions for domain errors; wrap technical exceptions with context - Create domain-specific exceptions (e.g., `MarketNotFoundException`) - Avoid broad `catch (Exception ex)` unless rethrowing/logging centrally ```java throw new MarketNotFoundException(slug); ``` ### Centralised Exception Handling ```java // [SPRING] @RestControllerAdvice [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: evidence-first; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: java-coding-standards, framework-specific, java, coding, standards, spring।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: java-kotlin-jvm-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `java-coding-standards`
- `framework-specific`
- `java`
- `coding`
- `standards`
- `spring`
- `boot`
- `quarkus`
- `services`
- `naming`
- `immutability`
- `optional`
- `usage`
- `streams`

### Invocation

```bash
nexus ask "<task>" --role java-coding-standards
nexus prompt --role java-coding-standards
nexus team role java-coding-standards
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `java-coding-standards` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `framework-specific` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `java` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `coding` | shapes design decisions in skills | configuration diff and validation output |
| `standards` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `spring` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `boot` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `quarkus` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected java-coding-standards, framework-specific, java surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
| G2 | safety | within the team's error budget and SLO |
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

Escalate when an assumption fails verification twice.
Primary teams: java-kotlin-jvm-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role java-coding-standards` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as java-coding-standards. Review the current state of java-coding-standards and list the top three risks ordered by task success.

Act as java-coding-standards. Produce a reversible plan to improve framework-specific with explicit verification commands and a rollback path.

Act as java-coding-standards. Explain to a newcomer in Bangla and English why java matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising java-coding-standards without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "java-coding-standards"
nexus vault bundle "java-coding-standards"
nexus routelearn record --task "..." --predicted general --actual java-coding-standards
nexus timeline add --role java-coding-standards --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `java-coding-standards` | measurement surface | `java-coding-standards` |
| `framework-specific` | core concept to verify | `java-coding-standards` |
| `java` | design constraint | `java-coding-standards` |
| `coding` | measurement surface | `java-coding-standards` |
| `standards` | review criterion | `java-coding-standards` |
| `spring` | review criterion | `java-coding-standards` |
| `boot` | review criterion | `java-coding-standards` |
| `quarkus` | design constraint | `java-coding-standards` |

### Search this handbook with the local vault

```bash
nexus vault search "java-coding-standards" --prefix playbooks/roles
nexus vault bundle "java-coding-standards java-coding-standards"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
