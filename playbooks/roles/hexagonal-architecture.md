# hexagonal-architecture

> Role ID: `hexagonal-architecture` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Design, implement, and refactor Ports & Adapters systems with clear domain boundaries, dependency inversion, and testable use-case orchestration across TypeScript, Java, Kotlin, and Go services. Use when introducing or refactoring toward Ports and Adapters, or when domain logic has become entangled with I/O. # Hexagonal Architecture Hexagonal architecture (Ports and Adapters) keeps business logic independent from frameworks, transport, and persistence details. The core app depends on abstract ports, and adapters implement those ports at the edges. ## When to Use - Building new features where long-term maintainability and testability matter. - Refactoring layered or framework-heavy code where domain logic is mixed with I/O concerns. - Supporting multiple interfaces for the same use case (HTTP, CLI, queue workers, cron jobs). - Replacing infrastructure (database, external APIs, message bus) without rewriting business rules. Use this skill when the request involves boundaries, domain-centric design, refactoring tightly coupled services, or decoupling application logic from specific libraries. ## Core Concepts - **Domain model**: Business rules and entities/value objects. No framework imports. - **Use cases (application layer)**: Orchestrate domain behavior and workflow steps. - **Inbound ports**: Contracts describing what the application can do (commands/queries/use-case interfaces). - **Outbound ports**: Contracts for dependencies the application needs (repositories, gateways, event publishers, clock, UUID, etc.). - **Adapters**: Infrastructure and delivery implementations of ports (HTTP controllers, DB repositories, queue consumers, SDK wrappers). - **Composition root**: Single wiring location where concrete adapters are bound to use cases. Outbound port interfaces usually live in the application layer (or in domain only when the abstraction is truly domain-level), while infrastructure adapters implement them. Dependency direction is always inward: - Adapters -> application/domain - Application -> port interfaces (inbound/outbound contracts) - Domain -> domain-only abstractions (no framework or infrastructure dependencies) - Domain -> nothing external ## How It Works ### Step 1: Model a use case boundary Define a single use case with a clear input and output DTO. Keep transport details (Express `req`, GraphQL `context`, job payload wrappers) outside this boundary. ### Step 2: Define outbound ports first Identify every side effect as a port: - persistence (`UserRepositoryPort`) - external calls (`BillingGatewayPort`) - cross-cutting (`LoggerPort`, `ClockPort`) Ports should model capabilities, not technologies. ### Step 3: Implement the use case with pure orchestration Use case class/function receives ports via constructor/arguments. It validates application-level invariants, coordinates domain rules, and returns plain data structures. ### Step 4: Build adapters at the edge - Inbound adapter converts protocol input to use-case input. - Outbound adapter maps app contracts to concrete APIs/ORM/query builders. - Mapping stays in adapters, not inside use cases. ### Step 5: Wire everything in a composition root Instantiate adapters, then inject them into use cases. Keep this wiring centralized to avoid hidden service-locator behavior. ### Step 6: Test per boundary - Unit test use cases with fake ports. - Integration test adapters with real infra dependencies. - E2E test user-facing flows through inbound adapters. ## Architecture Diagram ```mermaid flowchart LR Client["Client (HTTP/CLI/Worker)"] --> InboundAdapter["Inbound Adapter"] InboundAdapter -->|"calls"| UseCase["UseCase (Application Layer)"] UseCase -->|"uses"| OutboundPort["OutboundPort (Interface)"] OutboundAdapter["Outbound Adapter"] -->|"implements"| OutboundPort OutboundAdapter --> ExternalSystem["DB/API/Queue"] UseCase --> DomainModel["DomainModel"] ``` ## Suggested Module Layout Use feature-first organization with explicit boundaries: ```text src/ features/ orders/ domain/ Order.ts OrderPolicy.ts application/ ports/ inbound/ CreateOrder.ts outbound/ OrderRepositoryPort.ts PaymentGatewayPort.ts use-cases/ CreateOrderUseCase.ts adapters/ inbound/ http/ createOrderRoute.ts outbound/ postgres/ PostgresOrderRepository.ts stripe/ StripePaymentGateway.ts composition/ ordersContainer.ts ``` ## TypeScript Example ### Port definitions ```typescript export interface OrderRepositoryPort { save(order: Order): Promise<void>; findById(orderId: string): Promise<Order | null>; } export interface PaymentGatewayPort { authorize(input: { orderId: string; amountCents: number }): Promise<{ authorizationId: string }>; } ``` ### Use case ```typescript type CreateOrderInput = { orderId: string; amountCents: number; }; type CreateOrderOutput = { orderId: string; authorizationId: string; }; export class CreateOrderUseCase { constructor( private readonly orderRepository: OrderRepositoryPort, private readonly paymentGateway: PaymentGatewayPort ) {} async execute(input: CreateOrderInput): Promise<CreateOrderOutput> { const order = Order.create({ id: input.orderId, amountCents: input.amountCents }); const auth = await this.paymentGateway.authorize({ orderId: order.id, amountCents: order.amountCents, }); // markAuthorized returns a new Order instance; it does not mutate in place. const authorizedOrder = order.markAuthorized(auth.authorizationId); await this.orderRepository.save(authorizedOrder); return { orderId: order.id, authorizationId: auth.authorizationId, }; } } ``` ### Outbound adapter ```typescript export class PostgresOrderRepository implements OrderRepositoryPort { [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: evidence-first; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: hexagonal-architecture, use-case, design, implement, refactor, ports।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: full-stack-product-engineering-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `hexagonal-architecture`
- `use-case`
- `design`
- `implement`
- `refactor`
- `ports`
- `adapters`
- `clear`
- `domain`
- `boundaries`
- `dependency`
- `inversion`
- `testable`
- `orchestration`

### Invocation

```bash
nexus ask "<task>" --role hexagonal-architecture
nexus prompt --role hexagonal-architecture
nexus team role hexagonal-architecture
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `hexagonal-architecture` | must be verified before promotion to production | audit log or reproducible transcript |
| `use-case` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `design` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `implement` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `refactor` | must be verified before promotion to production | test report and reviewer sign-off |
| `ports` | a common source of silent regressions when changed | configuration diff and validation output |
| `adapters` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `clear` | shapes design decisions in skills | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected hexagonal-architecture, use-case, design surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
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
Primary teams: full-stack-product-engineering-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role hexagonal-architecture` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as hexagonal-architecture. Review the current state of hexagonal-architecture and list the top three risks ordered by task success.

Act as hexagonal-architecture. Produce a reversible plan to improve use-case with explicit verification commands and a rollback path.

Act as hexagonal-architecture. Explain to a newcomer in Bangla and English why design matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising hexagonal-architecture without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "hexagonal-architecture"
nexus vault bundle "hexagonal-architecture"
nexus routelearn record --task "..." --predicted general --actual hexagonal-architecture
nexus timeline add --role hexagonal-architecture --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `hexagonal-architecture` | measurement surface | `hexagonal-architecture` |
| `use-case` | design constraint | `hexagonal-architecture` |
| `design` | core concept to verify | `hexagonal-architecture` |
| `implement` | review criterion | `hexagonal-architecture` |
| `refactor` | core concept to verify | `hexagonal-architecture` |
| `ports` | design constraint | `hexagonal-architecture` |
| `adapters` | measurement surface | `hexagonal-architecture` |
| `clear` | core concept to verify | `hexagonal-architecture` |

### Search this handbook with the local vault

```bash
nexus vault search "hexagonal-architecture" --prefix playbooks/roles
nexus vault bundle "hexagonal-architecture hexagonal-architecture"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
