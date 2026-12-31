# regex-vs-llm-structured-text

> Role ID: `regex-vs-llm-structured-text` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Decision framework for parsing structured text (quizzes, forms, invoices, receipts, tables) with a hybrid regex-first pipeline — regex extraction handles 95%+ cheaply, a confidence scorer flags low-confidence items, and an LLM validator fixes only the edge cases. Use when choosing between regex and LLM for text extraction, building a cheap document parser, or optimizing extraction cost and accurac [... truncated on import] # Regex vs LLM for Structured Text Parsing A practical decision framework for parsing structured text (quizzes, forms, invoices, documents). The key insight: regex handles 95-98% of cases cheaply and deterministically. Reserve expensive LLM calls for the remaining edge cases. ## When to Activate - Parsing structured text with repeating patterns (questions, forms, tables) - Deciding between regex and LLM for text extraction - Building hybrid pipelines that combine both approaches - Optimizing cost/accuracy tradeoffs in text processing ## Decision Framework ``` Is the text format consistent and repeating? ├── Yes (>90% follows a pattern) → Start with Regex │ ├── Regex handles 95%+ → Done, no LLM needed │ └── Regex handles <95% → Add LLM for edge cases only └── No (free-form, highly variable) → Use LLM directly ``` ## Architecture Pattern ``` Source Text │ ▼ [Regex Parser] ─── Extracts structure (95-98% accuracy) │ ▼ [Text Cleaner] ─── Removes noise (markers, page numbers, artifacts) │ ▼ [Confidence Scorer] ─── Flags low-confidence extractions │ ├── High confidence (≥0.95) → Direct output │ └── Low confidence (<0.95) → [LLM Validator] → Output ``` ## Implementation ### 1. Regex Parser (Handles the Majority) ```python import re from dataclasses import dataclass @dataclass(frozen=True) class ParsedItem: id: str text: str choices: tuple[str, ...] answer: str confidence: float = 1.0 def parse_structured_text(content: str) -> list[ParsedItem]: """Parse structured text using regex patterns.""" pattern = re.compile( r"(?P<id>\d+)\.\s*(?P<text>.+?)\n" r"(?P<choices>(?:[A-D]\..+?\n)+)" r"Answer:\s*(?P<answer>[A-D])", re.MULTILINE | re.DOTALL, ) items = [] for match in pattern.finditer(content): choices = tuple( c.strip() for c in re.findall(r"[A-D]\.\s*(.+)", match.group("choices")) ) items.append(ParsedItem( id=match.group("id"), text=match.group("text").strip(), choices=choices, answer=match.group("answer"), )) return items ``` ### 2. Confidence Scoring Flag items that may need LLM review: ```python @dataclass(frozen=True) class ConfidenceFlag: item_id: str score: float reasons: tuple[str, ...] def score_confidence(item: ParsedItem) -> ConfidenceFlag: """Score extraction confidence and flag issues.""" reasons = [] score = 1.0 if len(item.choices) < 3: reasons.append("few_choices") score -= 0.3 if not item.answer: reasons.append("missing_answer") score -= 0.5 if len(item.text) < 10: reasons.append("short_text") score -= 0.2 return ConfidenceFlag( item_id=item.id, score=max(0.0, score), reasons=tuple(reasons), ) def identify_low_confidence( items: list[ParsedItem], threshold: float = 0.95, ) -> list[ConfidenceFlag]: """Return items below confidence threshold.""" flags = [score_confidence(item) for item in items] return [f for f in flags if f.score < threshold] ``` ### 3. LLM Validator (Edge Cases Only) ```python def validate_with_llm( item: ParsedItem, original_text: str, client, ) -> ParsedItem: """Use LLM to fix low-confidence extractions.""" response = client.messages.create( model="claude-haiku-4-5-20251001", # Cheapest model for validation max_tokens=500, messages=[{ "role": "user", "content": ( f"Extract the question, choices, and answer from this text.\n\n" f"Text: {original_text}\n\n" f"Current extraction: {item}\n\n" f"Return corrected JSON if needed, or 'CORRECT' if accurate." ), }], ) # Parse LLM response and return corrected item... return corrected_item ``` ### 4. Hybrid Pipeline ```python def process_document( content: str, *, llm_client=None, confidence_threshold: float = 0.95, ) -> list[ParsedItem]: """Full pipeline: regex -> confidence check -> LLM for edge cases.""" # Step 1: Regex extraction (handles 95-98%) items = parse_structured_text(content) # Step 2: Confidence scoring low_confidence = identify_low_confidence(items, confidence_threshold) if not low_confidence or llm_client is None: return items # Step 3: LLM validation (only for flagged items) low_conf_ids = {f.item_id for f in low_confidence} result = [] for item in items: if item.id in low_conf_ids: result.append(validate_with_llm(item, content, llm_client)) else: result.append(item) return result ``` ## Real-World Metrics From a production quiz parsing pipeline (410 items): | Metric | Value | |--------|-------| | Regex success rate | 98.0% | | Low confidence items | 8 (2.0%) | | LLM calls needed | ~5 | | Cost savings vs all-LLM | ~95% | | Test coverage | 93% | ## Best Practices - **Start with regex** — even imperfect regex gives you a baseline to improve - **Use confidence scoring** to programmatically identify what needs LLM help - **Use the cheapest LLM** for validation (Haiku-class models are sufficient) - **Never mutate** parsed items — return new instances from cleaning/validation steps - **TDD works well** for parsers — write tests for known patterns first, then edge cases - **Log metrics** (regex success rate, LLM call count) to track pipeline health [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: evidence-first; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: regex-vs-llm-structured-text, regex-first, low-confidence, decision, framework, parsing।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `regex-vs-llm-structured-text`
- `regex-first`
- `low-confidence`
- `decision`
- `framework`
- `parsing`
- `structured`
- `text`
- `quizzes`
- `forms`
- `invoices`
- `receipts`
- `tables`
- `hybrid`

### Invocation

```bash
nexus ask "<task>" --role regex-vs-llm-structured-text
nexus prompt --role regex-vs-llm-structured-text
nexus team role regex-vs-llm-structured-text
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `regex-vs-llm-structured-text` | provides a measurable signal for acceptance criteria | documented decision record |
| `regex-first` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `low-confidence` | must be verified before promotion to production | audit log or reproducible transcript |
| `decision` | shapes design decisions in skills | audit log or reproducible transcript |
| `framework` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `parsing` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `structured` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `text` | must be verified before promotion to production | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected regex-vs-llm-structured-text, regex-first, low-confidence surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | documented with a pass/fail artefact |
| G2 | safety | verified both in CI and on a realistic sample |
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role regex-vs-llm-structured-text` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as regex-vs-llm-structured-text. Review the current state of regex-vs-llm-structured-text and list the top three risks ordered by task success.

Act as regex-vs-llm-structured-text. Produce a reversible plan to improve regex-first with explicit verification commands and a rollback path.

Act as regex-vs-llm-structured-text. Explain to a newcomer in Bangla and English why low-confidence matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising regex-vs-llm-structured-text without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "regex-vs-llm-structured-text"
nexus vault bundle "regex-vs-llm-structured-text"
nexus routelearn record --task "..." --predicted general --actual regex-vs-llm-structured-text
nexus timeline add --role regex-vs-llm-structured-text --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `regex-vs-llm-structured-text` | review criterion | `regex-vs-llm-structured-text` |
| `regex-first` | design constraint | `regex-vs-llm-structured-text` |
| `low-confidence` | operational boundary | `regex-vs-llm-structured-text` |
| `decision` | core concept to verify | `regex-vs-llm-structured-text` |
| `framework` | design constraint | `regex-vs-llm-structured-text` |
| `parsing` | review criterion | `regex-vs-llm-structured-text` |
| `structured` | operational boundary | `regex-vs-llm-structured-text` |
| `text` | core concept to verify | `regex-vs-llm-structured-text` |

### Search this handbook with the local vault

```bash
nexus vault search "regex-vs-llm-structured-text" --prefix playbooks/roles
nexus vault bundle "regex-vs-llm-structured-text regex-vs-llm-structured-text"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
