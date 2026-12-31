# quarkus-patterns

> Role ID: `quarkus-patterns` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Quarkus 3.x LTS architecture patterns with Camel for messaging, RESTful API design, CDI services, data access with Panache, and async processing. Use for Java Quarkus backend work with event-driven architectures. Use when building or reviewing a Quarkus service, especially with Camel messaging or Panache data access. # Quarkus Development Patterns Quarkus 3.x architecture and API patterns for cloud-native, event-driven services with Apache Camel. ## When to Activate - Building REST APIs with JAX-RS or RESTEasy Reactive - Structuring resource → service → repository layers - Implementing event-driven patterns with Apache Camel and RabbitMQ - Configuring Hibernate Panache, caching, or reactive streams - Adding validation, exception mapping, or pagination - Setting up profiles for dev/staging/production environments (YAML config) - Custom logging with LogContext and Logback/Logstash encoder - Working with CompletableFuture for async operations - Implementing conditional flow processing - Working with GraalVM native compilation ## Service Layer with Multiple Dependencies ```java @Slf4j @ApplicationScoped @RequiredArgsConstructor public class OrderProcessingService { private final OrderValidator orderValidator; private final EventService eventService; private final OrderRepository orderRepository; private final FulfillmentPublisher fulfillmentPublisher; private final AuditPublisher auditPublisher; @Transactional public OrderReceipt process(CreateOrderCommand command) { ValidationResult validation = orderValidator.validate(command); if (!validation.valid()) { eventService.createErrorEvent(command, "ORDER_REJECTED", validation.message()); throw new WebApplicationException(validation.message(), Response.Status.BAD_REQUEST); } Order order = Order.from(command); orderRepository.persist(order); OrderReceipt receipt = OrderReceipt.from(order); fulfillmentPublisher.publishAsync(receipt); auditPublisher.publish("ORDER_ACCEPTED", receipt); eventService.createSuccessEvent(receipt, "ORDER_ACCEPTED"); log.info("Processed order {}", order.id); return receipt; } } ``` **Key Patterns:** - `@RequiredArgsConstructor` for constructor injection via Lombok - `@Slf4j` for Logback logging - `@Transactional` on service methods that write through Panache or repositories - Validate input before persistence or message publication - Event tracking for success/error scenarios - Async Camel message publishing ## Custom Logging Context Pattern (Logback) ```java @ApplicationScoped public class ProcessingService { public void processDocument(Document doc) { LogContext logContext = CustomLog.getCurrentContext(); try (SafeAutoCloseable ignored = CustomLog.startScope(logContext)) { // Add context to all log statements logContext.put("documentId", doc.getId().toString()); logContext.put("documentType", doc.getType()); logContext.put("userId", SecurityContext.getUserId()); log.info("Starting document processing"); // All logs within this scope inherit the context processInternal(doc); log.info("Document processing completed"); } catch (Exception e) { log.error("Document processing failed", e); throw e; } } } ``` **Logback Configuration (logback.xml):** ```xml <configuration> <appender name="CONSOLE" class="ch.qos.logback.core.ConsoleAppender"> <encoder class="net.logstash.logback.encoder.LogstashEncoder"> <includeContext>true</includeContext> <includeMdc>true</includeMdc> </encoder> </appender> <logger name="com.example" level="INFO"/> <root level="WARN"> <appender-ref ref="CONSOLE"/> </root> </configuration> ``` ## Event Service Pattern ```java @Slf4j @ApplicationScoped @RequiredArgsConstructor public class EventService { private final EventRepository eventRepository; private final ObjectMapper objectMapper; public void createSuccessEvent(Object payload, String eventType) { Objects.requireNonNull(payload, "Payload cannot be null"); Event event = new Event(); event.setType(eventType); event.setStatus(EventStatus.SUCCESS); event.setPayload(serializePayload(payload)); event.setTimestamp(Instant.now()); eventRepository.persist(event); log.info("Success event created: {}", eventType); } public void createErrorEvent(Object payload, String eventType, String errorMessage) { Objects.requireNonNull(payload, "Payload cannot be null"); if (errorMessage == null || errorMessage.isBlank()) { throw new IllegalArgumentException("Error message cannot be blank"); } Event event = new Event(); event.setType(eventType); event.setStatus(EventStatus.ERROR); event.setErrorMessage(errorMessage); event.setPayload(serializePayload(payload)); event.setTimestamp(Instant.now()); eventRepository.persist(event); log.error("Error event created: {} - {}", eventType, errorMessage); } private String serializePayload(Object payload) { try { return objectMapper.writeValueAsString(payload); } catch (JsonProcessingException e) { throw new IllegalStateException("Failed to serialize event payload", e); } } } ``` ## Camel Message Publishing (RabbitMQ) ```java @Slf4j @ApplicationScoped @RequiredArgsConstructor public class BusinessRulesPublisher { private final ProducerTemplate producerTemplate; public void publishSync(BusinessRulesPayload payload) { producerTemplate.sendBody( "direct:business-rules-publisher", payload ); } } ``` **Camel Route Configuration:** ```java [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: pragmatic; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: quarkus-patterns, 3.x, event-driven, quarkus, lts, architecture।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: full-stack-product-engineering-team, java-kotlin-jvm-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `quarkus-patterns`
- `3.x`
- `event-driven`
- `quarkus`
- `lts`
- `architecture`
- `patterns`
- `camel`
- `messaging`
- `restful`
- `api`
- `design`
- `cdi`
- `services`

### Invocation

```bash
nexus ask "<task>" --role quarkus-patterns
nexus prompt --role quarkus-patterns
nexus team role quarkus-patterns
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `quarkus-patterns` | a common source of silent regressions when changed | documented decision record |
| `3.x` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `event-driven` | a common source of silent regressions when changed | documented decision record |
| `quarkus` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `lts` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `architecture` | must be verified before promotion to production | test report and reviewer sign-off |
| `patterns` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `camel` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected quarkus-patterns, 3.x, event-driven surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
| G2 | safety | verified both in CI and on a realistic sample |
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

Escalate when an irreversible action is requested without approval.
Primary teams: full-stack-product-engineering-team, java-kotlin-jvm-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role quarkus-patterns` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as quarkus-patterns. Review the current state of quarkus-patterns and list the top three risks ordered by task success.

Act as quarkus-patterns. Produce a reversible plan to improve 3.x with explicit verification commands and a rollback path.

Act as quarkus-patterns. Explain to a newcomer in Bangla and English why event-driven matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising quarkus-patterns without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "quarkus-patterns"
nexus vault bundle "quarkus-patterns"
nexus routelearn record --task "..." --predicted general --actual quarkus-patterns
nexus timeline add --role quarkus-patterns --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `quarkus-patterns` | review criterion | `quarkus-patterns` |
| `3.x` | review criterion | `quarkus-patterns` |
| `event-driven` | operational boundary | `quarkus-patterns` |
| `quarkus` | review criterion | `quarkus-patterns` |
| `lts` | core concept to verify | `quarkus-patterns` |
| `architecture` | review criterion | `quarkus-patterns` |
| `patterns` | design constraint | `quarkus-patterns` |
| `camel` | review criterion | `quarkus-patterns` |

### Search this handbook with the local vault

```bash
nexus vault search "quarkus-patterns" --prefix playbooks/roles
nexus vault bundle "quarkus-patterns quarkus-patterns"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
