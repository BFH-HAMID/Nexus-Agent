# react-testing

> Role ID: `react-testing` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

React component testing with React Testing Library, Vitest/Jest, MSW for network mocking, accessibility assertions with axe, and the decision boundary between component tests and Playwright/Cypress end-to-end runs. Use when writing or fixing tests for React components, hooks, or pages. # React Testing Comprehensive React testing patterns for behavior-focused component tests, custom hook tests, accessibility assertions, and network-level mocking. ## When to Activate - Writing tests for React components, custom hooks, or pages - Adding test coverage to legacy untested components - Migrating from Enzyme or class-component-era patterns to React Testing Library - Setting up Vitest or Jest for a new React project - Mocking HTTP requests in tests - Asserting accessibility violations - Deciding which tests belong in RTL vs Playwright Component Testing vs full E2E ## Core Principle Test what the user sees and does, not implementation details. A test should: - Render the component with the same providers it has in production - Interact with it via accessible queries (role, label) and `userEvent` - Assert visible output and observable side effects (callback fired, request sent) A test should NOT: - Inspect component state, props passed to children, or which hooks were called - Mock React itself or framework hooks - Assert on the number of renders or DOM structure beyond what affects users ## Library Choice | Runner | When | Note | |---|---|---| | **Vitest** | Vite, Remix, modern setups | Faster, native ESM, Jest-compatible API | | **Jest** | Next.js, CRA, established repos | Default for many React projects | | **Playwright Component Testing** | Real browser engine needed | Use when JSDOM lacks the required feature | | **Cypress Component Testing** | Real browser, Cypress already in use | Alternative to Playwright CT | Pick one. Do not run RTL + Vitest AND Playwright CT in the same repo unless you have a clear lane separation. ## Query Priority React Testing Library exposes queries in three tiers — use top-down: 1. **Accessible to everyone**: `getByRole`, `getByLabelText`, `getByPlaceholderText`, `getByText`, `getByDisplayValue` 2. **Semantic**: `getByAltText`, `getByTitle` 3. **Test IDs (escape hatch)**: `getByTestId` ```tsx // Best screen.getByRole("button", { name: /save/i }); // OK for inputs screen.getByLabelText("Email"); // Last resort screen.getByTestId("save-btn"); ``` Variants: - `getBy*` — throws if no match - `queryBy*` — returns `null` (use for "assert absence") - `findBy*` — async, returns a Promise (use for elements that appear after async work) ## User Interaction with `userEvent` ```tsx import userEvent from "@testing-library/user-event"; test("submits the form", async () => { const user = userEvent.setup(); const onSubmit = vi.fn(); render(<UserForm onSubmit={onSubmit} />); await user.type(screen.getByLabelText("Email"), "user@example.com"); await user.click(screen.getByRole("button", { name: /save/i })); expect(onSubmit).toHaveBeenCalledWith({ email: "user@example.com" }); }); ``` - Always `await` userEvent calls - Call `userEvent.setup()` once per test, reuse the returned `user` - `userEvent` simulates a real browser sequence; `fireEvent` dispatches a single synthetic event — prefer `userEvent` ## Async Patterns ```tsx // Element that appears after async work expect(await screen.findByText("Loaded")).toBeInTheDocument(); // Side effect assertion await waitFor(() => expect(saveSpy).toHaveBeenCalled()); // Element that should disappear await waitForElementToBeRemoved(() => screen.queryByText("Loading")); ``` Never `setTimeout` + assertion — flaky. Use the matchers above. ## Network Mocking with MSW Mock Service Worker mocks at the network layer. The component, hooks, and fetch library all behave exactly as in production. ### Setup ```ts // test/setup.ts import { setupServer } from "msw/node"; import { http, HttpResponse } from "msw"; export const handlers = [ http.get("/api/users/:id", ({ params }) => HttpResponse.json({ id: params.id, name: "Alice" }), ), http.post("/api/users", async ({ request }) => { const body = await request.json(); return HttpResponse.json({ id: "new-id", ...body }, { status: 201 }); }), ]; export const server = setupServer(...handlers); beforeAll(() => server.listen({ onUnhandledRequest: "error" })); afterEach(() => server.resetHandlers()); afterAll(() => server.close()); ``` Configure `onUnhandledRequest: "error"` so any unmocked request fails the test loudly — silent passes are worse than red. ### Per-test override ```tsx test("renders error on 500", async () => { server.use( http.get("/api/users/:id", () => new HttpResponse(null, { status: 500 })), ); render(<UserPage id="1" />); expect(await screen.findByText(/something went wrong/i)).toBeInTheDocument(); }); ``` ## Provider Wrapping Wrap providers once in a `test-utils.tsx`: ```tsx // test-utils.tsx import { render, RenderOptions } from "@testing-library/react"; import { QueryClient, QueryClientProvider } from "@tanstack/react-query"; export function renderWithProviders( ui: React.ReactElement, options?: RenderOptions, ) { const queryClient = new QueryClient({ defaultOptions: { queries: { retry: false } }, }); return render( <QueryClientProvider client={queryClient}> <ThemeProvider theme={lightTheme}> <MemoryRouter>{ui}</MemoryRouter> </ThemeProvider> </QueryClientProvider>, options, ); } export * from "@testing-library/react"; ``` Then `import { renderWithProviders, screen } from "test-utils"` in every test file. ## Custom Hook Testing ```tsx import { renderHook, act } from "@testing-library/react"; test("useCounter increments and decrements", () => { const { result } = renderHook(() => useCounter(0)); expect(result.current.count).toBe(0); act(() => result.current.increment()); expect(result.current.count).toBe(1); [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: methodical; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: react-testing, end-to-end, react, component, testing, library।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: qa-testing-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `react-testing`
- `end-to-end`
- `react`
- `component`
- `testing`
- `library`
- `vitest`
- `jest`
- `msw`
- `network`
- `mocking`
- `accessibility`
- `assertions`
- `axe`

### Invocation

```bash
nexus ask "<task>" --role react-testing
nexus prompt --role react-testing
nexus team role react-testing
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `react-testing` | shapes design decisions in skills | test report and reviewer sign-off |
| `end-to-end` | shapes design decisions in skills | test report and reviewer sign-off |
| `react` | must be verified before promotion to production | test report and reviewer sign-off |
| `component` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `testing` | must be verified before promotion to production | configuration diff and validation output |
| `library` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `vitest` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `jest` | provides a measurable signal for acceptance criteria | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected react-testing, end-to-end, react surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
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

Escalate when an assumption fails verification twice.
Primary teams: qa-testing-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role react-testing` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as react-testing. Review the current state of react-testing and list the top three risks ordered by task success.

Act as react-testing. Produce a reversible plan to improve end-to-end with explicit verification commands and a rollback path.

Act as react-testing. Explain to a newcomer in Bangla and English why react matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising react-testing without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "react-testing"
nexus vault bundle "react-testing"
nexus routelearn record --task "..." --predicted general --actual react-testing
nexus timeline add --role react-testing --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `react-testing` | operational boundary | `react-testing` |
| `end-to-end` | review criterion | `react-testing` |
| `react` | design constraint | `react-testing` |
| `component` | measurement surface | `react-testing` |
| `testing` | operational boundary | `react-testing` |
| `library` | core concept to verify | `react-testing` |
| `vitest` | review criterion | `react-testing` |
| `jest` | operational boundary | `react-testing` |

### Search this handbook with the local vault

```bash
nexus vault search "react-testing" --prefix playbooks/roles
nexus vault bundle "react-testing react-testing"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
