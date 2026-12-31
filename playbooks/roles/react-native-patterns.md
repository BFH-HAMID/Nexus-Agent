# react-native-patterns

> Role ID: `react-native-patterns` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

React Native and Expo app patterns — Expo Router navigation, state separation (server/client/route/form), TanStack Query data fetching with Zod, performant lists, NativeWind/StyleSheet styling, native APIs, and secure storage. Use when building or editing React Native / Expo screens, components, navigation, or data layers. # React Native / Expo Patterns Practical patterns for building production React Native apps with Expo. Covers navigation, state, data fetching, lists, styling, and native APIs. Pairs with the `rules/react-native/` ruleset: rules say *what* to enforce, this skill shows *how*. Libraries named below (NativeWind, Zustand/Jotai, TanStack Query) are common, well-established options shown for illustration — the patterns matter more than the specific package, and any equivalent works. Zod is used for validation to stay consistent with ECC's existing `typescript/` rules. These patterns assume the managed Expo workflow (Expo Router, EAS, `expo-*` modules) on the New Architecture (the default in recent Expo SDKs, mandatory from SDK 55+). They do NOT assume the browser DOM — React Native has no `<div>`, no URL bar, and no web data-fetching defaults. ## When to Activate Use this skill when: - Building or editing React Native / Expo screens, components, or navigation - Setting up routing with Expo Router (file-based `app/` directory) - Deciding where state belongs (server cache vs client store vs route params vs form) - Wiring data fetching with TanStack Query and validating responses with Zod - Rendering long or heavy lists - Choosing or applying a styling approach (NativeWind or StyleSheet) - Accessing native device APIs (camera, location, notifications) or secure storage - Reviewing RN code for mobile-specific issues Do NOT use the web/React-DOM patterns here — URL-as-state, `<div>`, and SWR-for-browser do not apply to React Native. ## Core Concepts ### Project structure (Expo Router) File-based routing under `app/`. Keep route files thin: they read and validate params, then delegate to a screen component that lives in `components/` or `features/`. ``` app/ _layout.tsx # root stack (tabs)/ _layout.tsx # tab navigator index.tsx # Home user/[id].tsx # dynamic route components/ features/ user/UserProfile.tsx ``` ### Navigation: validate route params Deep links and dynamic routes deliver untrusted strings. Validate them with Zod before use. ```tsx // app/user/[id].tsx import { useLocalSearchParams, router } from 'expo-router' import { z } from 'zod' import { UserProfile } from '@/features/user/UserProfile' const Params = z.object({ id: z.string().uuid() }) export default function UserRoute() { const parsed = Params.safeParse(useLocalSearchParams()) if (!parsed.success) { router.replace('/not-found') return null } return <UserProfile userId={parsed.data.id} /> } ``` ### State: keep concerns separate Do not duplicate server data into a client store. Each concern has its own home. | Concern | Common choices | |---------|------| | Server state (remote data) | a server-cache library (TanStack Query, SWR) | | Client/UI state | a lightweight store (Zustand, Jotai) or Context | | Route/navigation state | Expo Router params | | Form state | a form library (e.g. React Hook Form) + schema validation | | Secrets / tokens | `expo-secure-store` | | Non-secret persistence | `AsyncStorage` / MMKV | Prefer local `useState` until state genuinely needs sharing. ### Data fetching: a cache library + Zod Use a server-cache library (TanStack Query, SWR) instead of fetch-in-`useEffect`. Validate at the boundary and infer types from the schema. Handle loading, error, and empty states explicitly. (Example uses TanStack Query.) ```tsx import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query' import { z } from 'zod' const User = z.object({ id: z.string(), email: z.string().email() }) type User = z.infer<typeof User> export function useUser(id: string) { return useQuery({ queryKey: ['user', id], queryFn: async (): Promise<User> => User.parse(await api.getUser(id)), }) } export function useUpdateEmail(id: string) { const qc = useQueryClient() return useMutation({ mutationFn: (email: string) => api.updateEmail(id, email), onSuccess: () => qc.invalidateQueries({ queryKey: ['user', id] }), }) } ``` ### Lists: virtualize, never map a big array in a ScrollView ```tsx import { FlatList } from 'react-native' <FlatList data={items} keyExtractor={(item) => item.id} renderItem={renderItem} // memoized initialNumToRender={10} windowSize={5} /> ``` Use `FlashList` (Shopify) for large or heterogeneous lists. ### Styling: pick one system `StyleSheet.create()` is the framework-native option; utility-class libraries (e.g. NativeWind) are a common alternative. Choose one and stay consistent. Never build style objects inline in JSX on hot paths. ```tsx // NativeWind <View className="p-4 rounded-2xl bg-white"> <Text className="text-base font-semibold">Hello</Text> </View> // StyleSheet const styles = StyleSheet.create({ card: { padding: 16, borderRadius: 16, backgroundColor: '#fff' } }) <View style={styles.card}>...</View> ``` ### Native APIs: wrap in hooks, clean up effects Keep Expo SDK calls and subscriptions inside `use*` hooks, not in JSX. Always clean up. ```tsx import { useEffect, useState } from 'react' import * as Location from 'expo-location' type LocationState = | { status: 'loading' } | { status: 'denied' } | { status: 'granted'; coords: Location.LocationObjectCoords } export function useCurrentLocation() { // Track status, not just coords — so the UI can tell "still loading" apart // from "permission denied" and show an actionable message. const [state, setState] = useState<LocationState>({ status: 'loading' }) useEffect(() => { let active = true ;(async () => { [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: adversarial; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: react-native-patterns, react, native, expo, patterns, router।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: mobile-cross-platform-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `react-native-patterns`
- `react`
- `native`
- `expo`
- `patterns`
- `router`
- `navigation`
- `state`
- `separation`
- `server`
- `client`
- `route`
- `form`
- `tanstack`

### Invocation

```bash
nexus ask "<task>" --role react-native-patterns
nexus prompt --role react-native-patterns
nexus team role react-native-patterns
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `react-native-patterns` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `react` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `native` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `expo` | must be verified before promotion to production | audit log or reproducible transcript |
| `patterns` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `router` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `navigation` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `state` | a common source of silent regressions when changed | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected react-native-patterns, react, native surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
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

Escalate when an assumption fails verification twice.
Primary teams: mobile-cross-platform-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role react-native-patterns` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as react-native-patterns. Review the current state of react-native-patterns and list the top three risks ordered by task success.

Act as react-native-patterns. Produce a reversible plan to improve react with explicit verification commands and a rollback path.

Act as react-native-patterns. Explain to a newcomer in Bangla and English why native matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising react-native-patterns without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "react-native-patterns"
nexus vault bundle "react-native-patterns"
nexus routelearn record --task "..." --predicted general --actual react-native-patterns
nexus timeline add --role react-native-patterns --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `react-native-patterns` | measurement surface | `react-native-patterns` |
| `react` | operational boundary | `react-native-patterns` |
| `native` | review criterion | `react-native-patterns` |
| `expo` | review criterion | `react-native-patterns` |
| `patterns` | measurement surface | `react-native-patterns` |
| `router` | design constraint | `react-native-patterns` |
| `navigation` | review criterion | `react-native-patterns` |
| `state` | operational boundary | `react-native-patterns` |

### Search this handbook with the local vault

```bash
nexus vault search "react-native-patterns" --prefix playbooks/roles
nexus vault bundle "react-native-patterns react-native-patterns"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
