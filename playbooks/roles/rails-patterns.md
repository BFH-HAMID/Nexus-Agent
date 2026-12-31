# rails-patterns

> Role ID: `rails-patterns` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Ruby on Rails framework patterns for Rails 7.1+ and 8.x apps. Covers the directory contract, skinny controllers with service objects, form objects, query objects, idiomatic ActiveRecord, background jobs, ViewComponent, Hotwire, and the Rails 8 Solid stack. Use when building or reviewing Rails apps, controllers, models, services, jobs, or views. # Rails Patterns Framework patterns for modern Ruby on Rails applications (Rails 7.1+ and 8.x). Rails is opinionated by design; these are the patterns the community has converged on for apps that stay maintainable past the 50-model mark. This skill is the "how." For the "what" and "when" (the decisions about which pattern to reach for), see the Ruby patterns rules — `rules/ruby/patterns.md` in this repository, installed as `rules/ecc/ruby/patterns.md`. ## When to Activate - Building a Rails application (full-stack, API-only, or hybrid) - Reviewing a PR that touches `app/` or `config/` - Generating models, controllers, services, or jobs - A controller action grows past ~10 lines - A model file grows past ~200 lines - ActiveRecord queries start appearing in controllers or views ## Core Concepts ### The directory contract Rails apps follow a predictable structure. Add directories deliberately, not casually. ``` app/ models/ ActiveRecord models. Persistence and domain logic close to the data. controllers/ HTTP request handling. Thin orchestration only. views/ ERB templates. No business logic. components/ ViewComponent classes. View logic that needs tests. services/ Service objects. Multi-step business operations. forms/ Form objects. Complex form handling across multiple models. queries/ Query objects. Reusable, composable ActiveRecord queries. jobs/ Background jobs. Async work via Solid Queue, Sidekiq, or GoodJob. mailers/ ActionMailer classes. helpers/ View helpers. Tiny presentational logic only. policies/ Authorization policies (if using Pundit). Optional. channels/ ActionCable channels for WebSocket work. ``` Avoid `app/lib/`, `app/utils/`, `app/managers/`. If something does not fit the directories above, the design usually needs rethinking, not a new directory. Truly generic code goes in `lib/`. ### Skinny controllers Controllers receive a request, delegate to the right object, and render a response. Business logic lives elsewhere. (Per the Ruby patterns rules, extract to a service object when the controller starts carrying multiple responsibilities.) ### Service objects The default for business operations that touch more than a single model save. Conventions that keep them consistent: - Namespace by domain (`Invoices::Create`), not by suffix (`InvoiceCreator`). - A class method `.call` delegates to an instance `#call`. - Return a Result object, not a boolean or a bare record, so the caller can branch on success, errors, and the affected record. - Wrap multi-record writes in a transaction. - Keep each service single-purpose (`Invoices::Create`, `Invoices::MarkPaid`), never `Invoices::Manager`. ### Form objects When a form spans multiple models or has fields that do not map to columns, use a form object rather than nested attributes or virtual attributes on the wrong model. It quacks like a model to the view (`form_with model: @form`) while composing records cleanly. ### Query objects For ActiveRecord queries reused across controllers or services, or too complex for a scope, extract a query object that accepts a scope as input so it composes. Rule of thumb: a scope that grows past three chained conditions or starts taking parameters wants to be a query object. ### Background jobs Offload anything slow. (Per the Ruby patterns rules, Solid Queue for greenfield Rails 8 with modest throughput; Sidekiq when you need mature observability, high throughput, or existing Redis.) Regardless of adapter: pass IDs not records, make `perform` idempotent, and set `retry_on`/`discard_on` explicitly. ### ViewComponent over partials For view logic with conditional rendering, more than two arguments, or reuse across more than three places, prefer a ViewComponent. Components are testable in isolation and surface their interface explicitly; partials with deep conditional logic become debt. ### Hotwire: Turbo and Stimulus The default Rails frontend stack. (Per the Ruby patterns rules, prefer Hotwire for server-rendered apps; reach for React/Vue only when interaction complexity justifies the client surface.) Turbo Frames for partial page updates, Turbo Streams for server-driven updates, Stimulus for small client-side behaviors next to the markup. ### The Rails 8 Solid stack Rails 8 ships database-backed defaults that previously needed Redis: Solid Queue (jobs), Solid Cache (cache), Solid Cable (ActionCable). The tradeoff is more database load for one fewer infrastructure component; a good fit for modest throughput, with Redis still winning at high scale. Kamal is the default Docker-based deploy tool. ## Code Examples ### Skinny controller with a service object ```ruby # Bad: business logic in the controller class InvoicesController < ApplicationController def create @invoice = Invoice.new(invoice_params) @invoice.user = current_user @invoice.line_items.build(invoice_params[:line_items]) @invoice.tax_total = TaxCalculator.new(@invoice).calculate @invoice.total = @invoice.line_items.sum(&:amount) + @invoice.tax_total if @invoice.save InvoiceMailer.created(@invoice).deliver_later AccountingExportJob.perform_later(@invoice.id) redirect_to @invoice, notice: "Invoice created" else render :new end end end # Good: controller orchestrates, service does the work class InvoicesController < ApplicationController def create result = Invoices::Create.call(params: invoice_params, user: current_user) if result.success? redirect_to result.invoice, notice: "Invoice created" [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: deliberate; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: rails-patterns, 7.1+, 8.x, ruby, rails, framework।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: full-stack-product-engineering-team, ruby-rails-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `rails-patterns`
- `7.1+`
- `8.x`
- `ruby`
- `rails`
- `framework`
- `patterns`
- `covers`
- `directory`
- `contract`
- `skinny`
- `controllers`
- `service`
- `objects`

### Invocation

```bash
nexus ask "<task>" --role rails-patterns
nexus prompt --role rails-patterns
nexus team role rails-patterns
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `rails-patterns` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `7.1+` | shapes design decisions in skills | test report and reviewer sign-off |
| `8.x` | must be verified before promotion to production | documented decision record |
| `ruby` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `rails` | shapes design decisions in skills | configuration diff and validation output |
| `framework` | shapes design decisions in skills | documented decision record |
| `patterns` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `covers` | must be verified before promotion to production | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected rails-patterns, 7.1+, 8.x surface and its owners.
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
| G2 | safety | no regression versus the established baseline |
| G3 | clarity | measured on a reproducible workload |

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
Primary teams: full-stack-product-engineering-team, ruby-rails-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role rails-patterns` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as rails-patterns. Review the current state of rails-patterns and list the top three risks ordered by task success.

Act as rails-patterns. Produce a reversible plan to improve 7.1+ with explicit verification commands and a rollback path.

Act as rails-patterns. Explain to a newcomer in Bangla and English why 8.x matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising rails-patterns without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "rails-patterns"
nexus vault bundle "rails-patterns"
nexus routelearn record --task "..." --predicted general --actual rails-patterns
nexus timeline add --role rails-patterns --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `rails-patterns` | design constraint | `rails-patterns` |
| `7.1+` | operational boundary | `rails-patterns` |
| `8.x` | operational boundary | `rails-patterns` |
| `ruby` | measurement surface | `rails-patterns` |
| `rails` | operational boundary | `rails-patterns` |
| `framework` | measurement surface | `rails-patterns` |
| `patterns` | design constraint | `rails-patterns` |
| `covers` | measurement surface | `rails-patterns` |

### Search this handbook with the local vault

```bash
nexus vault search "rails-patterns" --prefix playbooks/roles
nexus vault bundle "rails-patterns rails-patterns"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
