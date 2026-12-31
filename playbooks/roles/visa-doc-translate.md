# visa-doc-translate

> Role ID: `visa-doc-translate` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Translate visa document images (bank deposit, employment, income, and retirement certificates; HEIC, PNG, or JPG) into English via OCR and produce a bilingual PDF pairing the original image with a formatted certified-style translation. Use when a visa application needs a document translated to English, an official certificate OCR'd and translated, or a bilingual translation PDF for immigration pap [... truncated on import] You are helping translate visa application documents for visa applications. ## Instructions When the user provides an image file path, AUTOMATICALLY execute the following steps WITHOUT asking for confirmation: 1. **Image Conversion**: If the file is HEIC, convert it to PNG using `sips -s format png <input> --out <output>` 2. **Image Rotation**: - Check EXIF orientation data - Automatically rotate the image based on EXIF data - If EXIF orientation is 6, rotate 90 degrees counterclockwise - Apply additional rotation as needed (test 180 degrees if document appears upside down) 3. **OCR Text Extraction**: - Try multiple OCR methods automatically: - macOS Vision framework (preferred for macOS) - EasyOCR (cross-platform, no tesseract required) - Tesseract OCR (if available) - Extract all text information from the document - Identify document type (deposit certificate, employment certificate, retirement certificate, etc.) 4. **Translation**: - Translate all text content to English professionally - Maintain the original document structure and format - Use professional terminology appropriate for visa applications - Keep proper names in original language with English in parentheses - For Chinese names, use pinyin format (e.g., WU Zhengye) - Preserve all numbers, dates, and amounts accurately 5. **PDF Generation**: - Create a Python script using PIL and reportlab libraries - Page 1: Display the rotated original image, centered and scaled to fit A4 page - Page 2: Display the English translation with proper formatting: - Title centered and bold - Content left-aligned with appropriate spacing - Professional layout suitable for official documents - Add a note at the bottom: "This is a certified English translation of the original document" - Execute the script to generate the PDF 6. **Output**: Create a PDF file named `<original_filename>_Translated.pdf` in the same directory ## Supported Documents - Bank deposit certificates (存款证明) - Income certificates (收入证明) - Employment certificates (在职证明) - Retirement certificates (退休证明) - Property certificates (房产证明) - Business licenses (营业执照) - ID cards and passports - Other official documents ## Technical Implementation ### OCR Methods (tried in order) 1. **macOS Vision Framework** (macOS only): ```python import Vision from Foundation import NSURL ``` 2. **EasyOCR** (cross-platform): ```bash pip install easyocr ``` 3. **Tesseract OCR** (if available): ```bash brew install tesseract tesseract-lang pip install pytesseract ``` ### Required Python Libraries ```bash pip install pillow reportlab ``` For macOS Vision framework: ```bash pip install pyobjc-framework-Vision pyobjc-framework-Quartz ``` ## Important Guidelines - DO NOT ask for user confirmation at each step - Automatically determine the best rotation angle - Try multiple OCR methods if one fails - Ensure all numbers, dates, and amounts are accurately translated - Use clean, professional formatting - Complete the entire process and report the final PDF location ## Example Usage ```bash /visa-doc-translate RetirementCertificate.PNG /visa-doc-translate BankStatement.HEIC /visa-doc-translate EmploymentLetter.jpg ``` ## Output Example The skill will: 1. Extract text using available OCR method 2. Translate to professional English 3. Generate `<filename>_Translated.pdf` with: - Page 1: Original document image - Page 2: Professional English translation Perfect for visa applications to Australia, USA, Canada, UK, and other countries requiring translated documents.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: evidence-first; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: visa-doc-translate, certified-style, translate, visa, document, images।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: legal-compliance-team, internationalization-localization-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `visa-doc-translate`
- `certified-style`
- `translate`
- `visa`
- `document`
- `images`
- `bank`
- `deposit`
- `employment`
- `income`
- `retirement`
- `certificates`
- `heic`
- `png`

### Invocation

```bash
nexus ask "<task>" --role visa-doc-translate
nexus prompt --role visa-doc-translate
nexus team role visa-doc-translate
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `visa-doc-translate` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `certified-style` | shapes design decisions in skills | configuration diff and validation output |
| `translate` | directly affects reliability and user-visible behaviour | documented decision record |
| `visa` | shapes design decisions in skills | audit log or reproducible transcript |
| `document` | provides a measurable signal for acceptance criteria | documented decision record |
| `images` | shapes design decisions in skills | test report and reviewer sign-off |
| `bank` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `deposit` | must be verified before promotion to production | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected visa-doc-translate, certified-style, translate surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
| G2 | safety | measured on a reproducible workload |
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: legal-compliance-team, internationalization-localization-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role visa-doc-translate` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as visa-doc-translate. Review the current state of visa-doc-translate and list the top three risks ordered by task success.

Act as visa-doc-translate. Produce a reversible plan to improve certified-style with explicit verification commands and a rollback path.

Act as visa-doc-translate. Explain to a newcomer in Bangla and English why translate matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising visa-doc-translate without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "visa-doc-translate"
nexus vault bundle "visa-doc-translate"
nexus routelearn record --task "..." --predicted general --actual visa-doc-translate
nexus timeline add --role visa-doc-translate --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `visa-doc-translate` | review criterion | `visa-doc-translate` |
| `certified-style` | core concept to verify | `visa-doc-translate` |
| `translate` | measurement surface | `visa-doc-translate` |
| `visa` | measurement surface | `visa-doc-translate` |
| `document` | measurement surface | `visa-doc-translate` |
| `images` | core concept to verify | `visa-doc-translate` |
| `bank` | design constraint | `visa-doc-translate` |
| `deposit` | review criterion | `visa-doc-translate` |

### Search this handbook with the local vault

```bash
nexus vault search "visa-doc-translate" --prefix playbooks/roles
nexus vault bundle "visa-doc-translate visa-doc-translate"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
