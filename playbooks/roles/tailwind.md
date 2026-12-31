# tailwind

> Role ID: `tailwind` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Using TailwindCSS in Remotion. You can and should use TailwindCSS in Remotion, if TailwindCSS is installed in the project. Don't use `transition-*` or `animate-*` classes - always animate using the `useCurrentFrame()` hook. Tailwind must be installed and enabled first in a Remotion project - fetch <https://www.remotion.dev/docs/tailwind> using WebFetch for instructions.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: evidence-first; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: tailwind, tailwindcss, remotion, tailwind tailwindcss।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: full-stack-product-engineering-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `tailwind`
- `tailwindcss`
- `remotion`
- `tailwind tailwindcss`

### Invocation

```bash
nexus ask "<task>" --role tailwind
nexus prompt --role tailwind
nexus team role tailwind
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `tailwind` | shapes design decisions in skills | test report and reviewer sign-off |
| `tailwindcss` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `remotion` | must be verified before promotion to production | audit log or reproducible transcript |
| `tailwind tailwindcss` | must be verified before promotion to production | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected tailwind, tailwindcss, remotion surface and its owners.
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

Escalate when an assumption fails verification twice.
Primary teams: full-stack-product-engineering-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role tailwind` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as tailwind. Review the current state of tailwind and list the top three risks ordered by task success.

Act as tailwind. Produce a reversible plan to improve tailwindcss with explicit verification commands and a rollback path.

Act as tailwind. Explain to a newcomer in Bangla and English why remotion matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising tailwind without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "tailwind"
nexus vault bundle "tailwind"
nexus routelearn record --task "..." --predicted general --actual tailwind
nexus timeline add --role tailwind --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `tailwind` | review criterion | `tailwind` |
| `tailwindcss` | review criterion | `tailwind` |
| `remotion` | measurement surface | `tailwind` |
| `tailwind tailwindcss` | operational boundary | `tailwind` |

### Search this handbook with the local vault

```bash
nexus vault search "tailwind" --prefix playbooks/roles
nexus vault bundle "tailwind tailwind"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
