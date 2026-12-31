# vue-patterns

> Role ID: `vue-patterns` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Vue.js 3 Composition API patterns, component architecture, reactivity best practices, Pinia state management, Vue Router navigation, and Nuxt SSR patterns. Activates for Vue, Nuxt, Vite, or Pinia projects. Use when building or reviewing Vue 3, Nuxt, or Pinia code — Composition API, reactivity, or router navigation. # Vue.js Patterns and Best Practices Comprehensive guide for Vue.js 3 development using Composition API (`<script setup>`), covering component design, reactivity, state management, routing, testing, and SSR patterns. Nuxt-specific guidance is included where it differs from vanilla Vue. ## When to Activate Activate this skill when: - The project uses Vue.js (any version), Nuxt, Vite + Vue, or Pinia. - The user asks about Vue component architecture, composables, reactivity, or state management. - Reviewing Vue Single-File Components (`.vue` files). - Setting up Vue Router, Pinia stores, or Vite/Vitest configuration. - Discussing Vue-specific performance, security, or SSR patterns. --- ## 1. Project Structure ### Recommended Layout (Feature-First) ``` src/ ├── api/ # API client and endpoint definitions ├── assets/ # Static assets (images, fonts, icons) ├── components/ # Shared/reusable components │ ├── base/ # Base UI primitives (Button, Input, Modal) │ └── features/ # Feature-specific shared components ├── composables/ # Reusable Composition API logic ├── layouts/ # Page layouts (optional) ├── pages/ # Route-level page components ├── router/ # Vue Router configuration ├── stores/ # Pinia stores ├── types/ # TypeScript type definitions ├── utils/ # Pure utility functions └── App.vue # Root component ``` ### File Naming | Convention | When to Use | |-----------|-------------| | `PascalCase.vue` | All components (enforced by `vue/multi-word-component-names`) | | `useCamelCase.ts` | Composables | | `camelCase.ts` | Utilities, API clients, types | | `kebab-case` directories | Route segments, feature folders | --- ## 2. Component Architecture ### Single-File Component Order ```vue <script setup lang="ts"> // 1. Imports (vue → ecosystem → absolute → relative) // 2. Props & Emits & Slots // 3. Composables // 4. Local state (ref/reactive) // 5. Computed properties // 6. Methods // 7. Watchers // 8. Lifecycle hooks </script> <template> <!-- Template content --> </template> <style scoped> /* Scoped styles */ </style> ``` ### Presentational vs Container - **Container components**: Own data fetching, state, and side effects. Render presentational components. - **Presentational components**: Receive props, emit events. No API calls, no store access. Pure rendering. ### Props Best Practices ```ts // Type-based props with defaults interface Props { label: string; variant?: "primary" | "secondary"; disabled?: boolean; items: Item[]; } const props = withDefaults(defineProps<Props>(), { variant: "primary", disabled: false, }); ``` - Always provide `type`, and `required`/`default` where appropriate. - Boolean props: `isXxx`, `hasXxx`, `canXxx`. - Never mutate props — emit events instead. - For v-model binding, use `defineModel()` (Vue 3.4+) or `modelValue` + `update:modelValue`. ### Events ```ts const emit = defineEmits<{ submit: []; "update:modelValue": [value: string]; select: [id: string, index: number]; }>(); ``` - Use kebab-case in templates (`@update:model-value`). - Use camelCase in script (`emit("update:modelValue", val)`). --- ## 3. Composables (Reusable Logic) ### Structure ```ts // composables/useDebounce.ts export function useDebounce<T>(value: MaybeRef<T>, delay: number): Ref<T> { const debounced = ref(toValue(value)) as Ref<T>; let timer: ReturnType<typeof setTimeout>; watch( () => toValue(value), (newVal) => { clearTimeout(timer); timer = setTimeout(() => { debounced.value = newVal; }, delay); } ); onUnmounted(() => clearTimeout(timer)); return readonly(debounced); } ``` ### Rules - Must start with `use` prefix. - Return reactive values (`ref`, `computed`, `reactive`), never plain primitives. - Accept reactive inputs via `MaybeRef` / `toRef()` / `toValue()`. - Clean up side effects in `onUnmounted` or watcher `onCleanup`. - No module-scope side effects. ### vs Mixins Composables replace Vue 2 mixins entirely: - **Mixins**: Opaque data flow, source-of-truth collisions, name conflicts. - **Composables**: Explicit imports, clear return values, composable and tree-shakable. --- ## 4. State Management ### When to Use What | Pattern | Use Case | |---------|----------| | `ref()` / `reactive()` | Local component state | | Props + Emits | Parent-child communication | | Provide / Inject | Theme, config, plugin API | | Pinia store | Global, shared, complex state | | Server state composable | API data with caching (wrap `fetch`/TanStack Query) | ### Pinia Setup Store (Preferred) ```ts // stores/useCartStore.ts export const useCartStore = defineStore("cart", () => { const items = ref<CartItem[]>([]); const isLoading = ref(false); const totalPrice = computed(() => items.value.reduce((sum, i) => sum + i.price * i.quantity, 0) ); const itemCount = computed(() => items.value.reduce((sum, i) => sum + i.quantity, 0) ); async function addItem(productId: string) { isLoading.value = true; try { const item = await fetchProduct(productId); const existing = items.value.find(i => i.id === item.id); if (existing) existing.quantity++; else items.value.push({ ...item, quantity: 1 }); } finally { isLoading.value = false; } } return { items, isLoading, totalPrice, itemCount, addItem }; }); ``` - Use Setup Store syntax (not Options Store). - Prefer actions for business-level mutations and `$patch()` for grouped updates. - Every async action: handle loading + success + error. --- ## 5. Vue Router ### Route Definitions [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: pragmatic; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: vue-patterns, vue.js, composition, api, patterns, component।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: full-stack-product-engineering-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `vue-patterns`
- `vue.js`
- `composition`
- `api`
- `patterns`
- `component`
- `architecture`
- `reactivity`
- `practices`
- `pinia`
- `state`
- `management`
- `vue`
- `router`

### Invocation

```bash
nexus ask "<task>" --role vue-patterns
nexus prompt --role vue-patterns
nexus team role vue-patterns
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `vue-patterns` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `vue.js` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `composition` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `api` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `patterns` | shapes design decisions in skills | audit log or reproducible transcript |
| `component` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `architecture` | provides a measurable signal for acceptance criteria | documented decision record |
| `reactivity` | shapes design decisions in skills | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected vue-patterns, vue.js, composition surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
| G2 | safety | measured on a reproducible workload |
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

Escalate when an assumption fails verification twice.
Primary teams: full-stack-product-engineering-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role vue-patterns` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as vue-patterns. Review the current state of vue-patterns and list the top three risks ordered by task success.

Act as vue-patterns. Produce a reversible plan to improve vue.js with explicit verification commands and a rollback path.

Act as vue-patterns. Explain to a newcomer in Bangla and English why composition matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising vue-patterns without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "vue-patterns"
nexus vault bundle "vue-patterns"
nexus routelearn record --task "..." --predicted general --actual vue-patterns
nexus timeline add --role vue-patterns --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `vue-patterns` | review criterion | `vue-patterns` |
| `vue.js` | operational boundary | `vue-patterns` |
| `composition` | review criterion | `vue-patterns` |
| `api` | review criterion | `vue-patterns` |
| `patterns` | review criterion | `vue-patterns` |
| `component` | review criterion | `vue-patterns` |
| `architecture` | design constraint | `vue-patterns` |
| `reactivity` | measurement surface | `vue-patterns` |

### Search this handbook with the local vault

```bash
nexus vault search "vue-patterns" --prefix playbooks/roles
nexus vault bundle "vue-patterns vue-patterns"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
