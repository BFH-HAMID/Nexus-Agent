# windows-desktop-e2e

> Role ID: `windows-desktop-e2e` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

E2E testing for Windows native desktop apps (WPF, WinForms, Win32/MFC, Qt) using pywinauto and Windows UI Automation. Use when writing E2E tests for a Windows native desktop app with pywinauto or UI Automation. # Windows Desktop E2E Testing End-to-end testing for Windows native desktop applications using **pywinauto** backed by Windows UI Automation (UIA). Covers WPF, WinForms, Win32/MFC, and Qt (5.x / 6.x) — with Qt-specific guidance as a dedicated section. ## When to Activate - Writing or running E2E tests for a Windows native desktop application - Setting up a desktop GUI test suite from scratch - Diagnosing flaky or failing desktop automation tests - Adding testability (AutomationId, accessible names) to an existing app - Integrating desktop E2E into a CI/CD pipeline (GitHub Actions `windows-latest`) ### When NOT to Use - Web applications → use `e2e-testing` skill (Playwright) - Electron / CEF / WebView2 apps → the HTML layer needs browser automation, not UIA - Mobile apps → use platform-specific tools (UIAutomator, XCUITest) - Pure unit or integration tests that don't need a running GUI ## Core Concepts All Windows desktop automation relies on **UI Automation (UIA)**, a Windows-built-in accessibility API. Every supported framework exposes a tree of UIA elements with properties Claude can read and act on: ``` Your test (Python) └── pywinauto (UIA backend) └── Windows UI Automation API ← built into Windows, framework-agnostic └── App's UIA provider ← each framework ships its own └── Running .exe ``` **UIA quality by framework:** | Framework | AutomationId | Reliability | Notes | |-----------|-------------|-------------|-------| | WPF | 5/5 | Excellent | `x:Name` maps directly to AutomationId | | WinForms | 4/5 | Good | `AccessibleName` = AutomationId | | UWP / WinUI 3 | 5/5 | Excellent | Full Microsoft support | | Qt 6.x | 5/5 | Excellent | Accessibility enabled by default; class names change to `Qt6*` | | Qt 5.15+ | 4/5 | Good | Improved Accessibility module | | Qt 5.7–5.14 | 3/5 | Fair | Needs `QT_ACCESSIBILITY=1`; objectName manual | | Win32 / MFC | 3/5 | Fair | Control IDs accessible; text matching common | ## Setup & Prerequisites ```bash # Python 3.8+, Windows only pip install pywinauto pytest pytest-html Pillow pytest-timeout # Optional: screen recording # Install ffmpeg and add to PATH: https://ffmpeg.org/download.html ``` Verify UIA is reachable: ```python from pywinauto import Desktop Desktop(backend="uia").windows() # lists all top-level windows ``` Install **Accessibility Insights for Windows** (free, from Microsoft) — your DevTools equivalent for inspecting the UIA element tree before writing any test. ## Testability Setup (by Framework) The single most impactful thing you can do is **give every interactive control a stable AutomationId** before writing tests. ### WPF ```xml <!-- XAML: x:Name becomes AutomationId automatically --> <TextBox x:Name="usernameInput" /> <PasswordBox x:Name="passwordInput" /> <Button x:Name="btnLogin" Content="Login" /> <TextBlock x:Name="lblError" /> ``` ### WinForms ```csharp // Set in designer or code usernameInput.AccessibleName = "usernameInput"; passwordInput.AccessibleName = "passwordInput"; btnLogin.AccessibleName = "btnLogin"; lblError.AccessibleName = "lblError"; ``` ### Win32 / MFC ```cpp // Control resource IDs in .rc file are exposed as AutomationId strings // IDC_EDIT_USERNAME -> AutomationId "1001" // Prefer SetWindowText for Name; add IAccessible for richer support ``` ### Qt — see dedicated section below --- ## Page Object Model ``` tests/ ├── conftest.py # app launch fixture, failure screenshot ├── pytest.ini ├── config.py ├── pages/ │ ├── __init__.py # required for imports │ ├── base_page.py # locators, wait, screenshot helpers │ ├── login_page.py │ └── main_page.py ├── tests/ │ ├── __init__.py │ ├── test_login.py │ └── test_main_flow.py └── artifacts/ # screenshots, videos, logs ``` ### base_page.py ```python import os, time from pywinauto import Desktop from config import ACTION_TIMEOUT, ARTIFACT_DIR class BasePage: def __init__(self, window): self.window = window # --- Locators (priority order) --- def by_id(self, auto_id, **kw): """AutomationId — most stable. Use as first choice.""" return self.window.child_window(auto_id=auto_id, **kw) def by_name(self, name, **kw): """Visible text / accessible name.""" return self.window.child_window(title=name, **kw) def by_class(self, cls, index=0, **kw): """Control class + index — fragile, avoid if possible.""" return self.window.child_window(class_name=cls, found_index=index, **kw) # --- Waits --- def wait_visible(self, spec, timeout=ACTION_TIMEOUT): spec.wait("visible", timeout=timeout) return spec def wait_gone(self, spec, timeout=ACTION_TIMEOUT): spec.wait_not("visible", timeout=timeout) return spec def wait_window(self, title, timeout=ACTION_TIMEOUT): """Wait for a new top-level window (dialogs, child windows).""" dlg = Desktop(backend="uia").window(title=title) dlg.wait("visible", timeout=timeout) return dlg def wait_until(self, fn, timeout=ACTION_TIMEOUT, interval=0.3): """Poll an arbitrary condition — use when UIA events are unreliable.""" deadline = time.time() + timeout while time.time() < deadline: try: if fn(): return True except Exception: pass time.sleep(interval) raise TimeoutError(f"Condition not met within {timeout}s") # --- Actions --- def click(self, spec): self.wait_visible(spec) spec.click_input() def type_text(self, spec, text): self.wait_visible(spec) ctrl = spec.wrapper_object() try: [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: pragmatic; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: windows-desktop-e2e, e2e, testing, windows, native, desktop।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: qa-testing-team, desktop-embedded-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `windows-desktop-e2e`
- `e2e`
- `testing`
- `windows`
- `native`
- `desktop`
- `wpf`
- `winforms`
- `win32`
- `mfc`
- `pywinauto`
- `automation`
- `writing`
- `tests`

### Invocation

```bash
nexus ask "<task>" --role windows-desktop-e2e
nexus prompt --role windows-desktop-e2e
nexus team role windows-desktop-e2e
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `windows-desktop-e2e` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `e2e` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `testing` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `windows` | must be verified before promotion to production | configuration diff and validation output |
| `native` | shapes design decisions in skills | configuration diff and validation output |
| `desktop` | shapes design decisions in skills | documented decision record |
| `wpf` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `winforms` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected windows-desktop-e2e, e2e, testing surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
| G2 | safety | documented with a pass/fail artefact |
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
Primary teams: qa-testing-team, desktop-embedded-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role windows-desktop-e2e` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as windows-desktop-e2e. Review the current state of windows-desktop-e2e and list the top three risks ordered by task success.

Act as windows-desktop-e2e. Produce a reversible plan to improve e2e with explicit verification commands and a rollback path.

Act as windows-desktop-e2e. Explain to a newcomer in Bangla and English why testing matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising windows-desktop-e2e without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "windows-desktop-e2e"
nexus vault bundle "windows-desktop-e2e"
nexus routelearn record --task "..." --predicted general --actual windows-desktop-e2e
nexus timeline add --role windows-desktop-e2e --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `windows-desktop-e2e` | core concept to verify | `windows-desktop-e2e` |
| `e2e` | design constraint | `windows-desktop-e2e` |
| `testing` | review criterion | `windows-desktop-e2e` |
| `windows` | core concept to verify | `windows-desktop-e2e` |
| `native` | review criterion | `windows-desktop-e2e` |
| `desktop` | core concept to verify | `windows-desktop-e2e` |
| `wpf` | design constraint | `windows-desktop-e2e` |
| `winforms` | operational boundary | `windows-desktop-e2e` |

### Search this handbook with the local vault

```bash
nexus vault search "windows-desktop-e2e" --prefix playbooks/roles
nexus vault bundle "windows-desktop-e2e windows-desktop-e2e"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
