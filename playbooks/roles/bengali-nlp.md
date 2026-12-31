# bengali-nlp

> Role ID: `bengali-nlp` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Bengali (Bangla) text processing patterns including Unicode normalization, script detection, tokenization, conjunct handling, and Bangla-specific NLP best practices for AI applications. # Bengali (Bangla) NLP Patterns Best practices for processing, storing, and displaying Bengali text in software applications and AI systems. ## When to Activate - Working with Bengali/Bangla text data - Building apps targeting Bengali-speaking users - Processing NCTB (National Curriculum and Textbook Board) educational content - Implementing Bengali search, autocomplete, or text input - Training or fine-tuning LLMs on Bengali data - Building Bengali chatbots or conversational AI - Handling mixed Bengali-English (Banglish) text ## Bengali Unicode and Script Handling ### Unicode Range Bengali script occupies U+0980–U+09FF. Key character classes: ``` U+0981–U+0983 Chandrabindu, Anusvara, Visarga U+0985–U+0994 Independent vowels (অ আ ই ঈ উ ঊ ঋ ঌ এ ঐ ও ঔ) U+0995–U+09B0 Consonants (ক–র) U+09B2 ল U+09B6–U+09B9 শ ষ স হ U+09DC, U+09DD, U+09DF Additional consonants (ড়, ঢ়, য়) U+09BC Nukta U+09BE–U+09C8 Dependent vowel signs (কার): া ি ী ু ূ ৃ ে ৈ U+09CB–U+09CC Dependent vowel signs: ো ৌ U+09CD Hasanta (virama) — forms conjuncts U+09CE Khanda Ta (ৎ) U+09D7 AU length mark U+09E0–U+09E3 Extended vowels U+09E6–U+09EF Bengali digits: ০১২৩৪৫৬৭৮৯ U+09F0–U+09F1 Assamese letters: ৰ (ra with middle diagonal), ৱ (ra with lower diagonal) U+09F2–U+09F3 Rupee mark ৲ and rupee sign ৳ U+09F4–U+09F9 Historic currency numerators ৴ ৵ ৶ ৷ ৸ and denominator ৹ U+09FA Isshar ৺ ``` ### Normalization Always normalize Bengali text to NFC before comparison, storage, or search: ```python import unicodedata def normalize_bangla(text: str) -> str: """Normalize Bengali text to NFC form.""" return unicodedata.normalize("NFC", text) # NFC composes characters: base + combining marks -> precomposed text_nfd = "ক\u09C7\u09BE" # decomposed form of "কো" text_nfc = normalize_bangla(text_nfd) assert text_nfc == "কো" assert text_nfc == normalize_bangla(text_nfc) # idempotent ``` ```javascript // JavaScript function normalizeBangla(text) { return text.normalize('NFC'); } ``` ### Conjunct Consonants (যুক্তবর্ণ) Bengali conjuncts are formed with Hasanta (্) between consonants: ``` ক + ্ + ষ = ক্ষ (ksha) স + ্ + ত = স্ত (sta) ন + ্ + ত + ্ + র = ন্ত্র (ntra) ``` **Never split strings in the middle of a conjunct.** Use grapheme cluster boundaries: ```python import regex # pip install regex def grapheme_length(text: str) -> int: """Count user-perceived characters (grapheme clusters).""" return len(regex.findall(r"\X", text)) # "ক্ষ" is 1 grapheme but 3 code points (ক + ্ + ষ) assert grapheme_length("ক্ষ") == 1 assert len("ক্ষ") == 3 # code point count — wrong for display ``` ```javascript // JavaScript — use Intl.Segmenter for grapheme-safe operations function graphemeLength(text) { const segmenter = new Intl.Segmenter('bn', { granularity: 'grapheme' }); return [...segmenter.segment(text)].length; } ``` ### Bengali Digits Handle both Bengali (০-৯) and ASCII (0-9) digits: ```python BANGLA_DIGITS = "০১২৩৪৫৬৭৮৯" ASCII_DIGITS = "0123456789" def bangla_to_ascii_digits(text: str) -> str: table = str.maketrans(BANGLA_DIGITS, ASCII_DIGITS) return text.translate(table) def ascii_to_bangla_digits(text: str) -> str: table = str.maketrans(ASCII_DIGITS, BANGLA_DIGITS) return text.translate(table) ``` ## Tokenization ### Word Boundary Detection Bengali uses spaces between words, but compound words and postpositions can complicate tokenization: ```python import re def tokenize_bangla(text: str) -> list[str]: """Basic Bengali tokenizer — split on whitespace and punctuation.""" # Remove Bengali and ASCII punctuation, but preserve decimal points text = re.sub(r'(?<!\d)\.|\.(?!\d)|[।,;:!?\-\'"()\[\]{}]', ' ', text) return [token for token in text.split() if token] # For production, use a trained tokenizer: # - bnlp (pip install bnlp_toolkit) # - stanza with Bengali model # - spaCy with Bengali pipeline ``` ### Using bnlp Toolkit ```python from bnlp import NLTKTokenizer tokenizer = NLTKTokenizer() tokens = tokenizer.word_tokenize("আমি বাংলায় গান গাই।") # ['আমি', 'বাংলায়', 'গান', 'গাই', '।'] ``` ### Handling Postpositions and Case Markers Bengali postpositions attach to nouns. Tokenizers should be aware of common suffixes: ``` -এর (possessive), -তে (locative), -কে (accusative) -র (possessive after vowel), -য় (locative variant) ``` ## Text Processing Patterns ### Script Detection ```python import re def is_bangla(text: str) -> bool: """Check if text contains Bengali script characters.""" return bool(re.search(r'[\u0980-\u09FF]', text)) def bangla_ratio(text: str) -> float: """Return the ratio of Bengali characters in text.""" if not text: return 0.0 bangla_chars = len(re.findall(r'[\u0980-\u09FF]', text)) return bangla_chars / len(text) ``` ### Stop Words Common Bengali stop words to filter in search/NLP pipelines: ```python BANGLA_STOP_WORDS = { "এবং", "ও", "এ", "এই", "সেই", "তার", "যে", "একটি", "করে", "হয়", "আর", "কিন্তু", "তবে", "যদি", "তাহলে", "আমি", "তুমি", "সে", "আমরা", "তোমরা", "তারা", "হবে", "ছিল", "আছে", "থেকে", "জন্য", "সাথে", "পর", "আগে", "উপর", "নিচে", "মধ্যে", "দিয়ে", "কি", "কে", "কোন", "কোথায়", "কেন", "কিভাবে", "হ্যাঁ", "অনেক", "কিছু", "সব", "প্রতি", } ``` Keep negators such as `না`, `নয়`, and `নেই` out of a generic stop-word list. They change intent and sentiment, so remove them only for a task that explicitly models negation elsewhere. ### Sorting and Collation Bengali has a defined sort order (স্বরবর্ণ before ব্যঞ্জনবর্ণ). Use locale-aware sorting: ```python # Preferred: use PyICU for reliable Bengali collation (pip install PyICU) try: import icu collator = icu.Collator.createInstance(icu.Locale("bn_BD")) [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: evidence-first; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: bengali-nlp, bangla-specific, bengali, bangla, text, processing।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: ai-ml-engineering-team, nlp-computer-vision-team, internationalization-localization-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `bengali-nlp`
- `bangla-specific`
- `bengali`
- `bangla`
- `text`
- `processing`
- `patterns`
- `including`
- `unicode`
- `normalization`
- `script`
- `detection`
- `tokenization`
- `conjunct`

### Invocation

```bash
nexus ask "<task>" --role bengali-nlp
nexus prompt --role bengali-nlp
nexus team role bengali-nlp
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `bengali-nlp` | shapes design decisions in skills | test report and reviewer sign-off |
| `bangla-specific` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `bengali` | shapes design decisions in skills | documented decision record |
| `bangla` | must be verified before promotion to production | audit log or reproducible transcript |
| `text` | a common source of silent regressions when changed | configuration diff and validation output |
| `processing` | must be verified before promotion to production | test report and reviewer sign-off |
| `patterns` | shapes design decisions in skills | documented decision record |
| `including` | a common source of silent regressions when changed | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected bengali-nlp, bangla-specific, bengali surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | verified both in CI and on a realistic sample |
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

Escalate when an assumption fails verification twice.
Primary teams: ai-ml-engineering-team, nlp-computer-vision-team, internationalization-localization-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role bengali-nlp` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as bengali-nlp. Review the current state of bengali-nlp and list the top three risks ordered by task success.

Act as bengali-nlp. Produce a reversible plan to improve bangla-specific with explicit verification commands and a rollback path.

Act as bengali-nlp. Explain to a newcomer in Bangla and English why bengali matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising bengali-nlp without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "bengali-nlp"
nexus vault bundle "bengali-nlp"
nexus routelearn record --task "..." --predicted general --actual bengali-nlp
nexus timeline add --role bengali-nlp --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `bengali-nlp` | measurement surface | `bengali-nlp` |
| `bangla-specific` | review criterion | `bengali-nlp` |
| `bengali` | operational boundary | `bengali-nlp` |
| `bangla` | measurement surface | `bengali-nlp` |
| `text` | design constraint | `bengali-nlp` |
| `processing` | review criterion | `bengali-nlp` |
| `patterns` | measurement surface | `bengali-nlp` |
| `including` | operational boundary | `bengali-nlp` |

### Search this handbook with the local vault

```bash
nexus vault search "bengali-nlp" --prefix playbooks/roles
nexus vault bundle "bengali-nlp bengali-nlp"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
