# django-celery

> Role ID: `django-celery` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Django + Celery async task patterns — configuration, task design, beat scheduling, retries, canvas workflows, monitoring, and testing. Use when adding background jobs, scheduled tasks, or async processing to a Django app. # Django + Celery Async Task Patterns Production-grade patterns for background task processing in Django using Celery with Redis or RabbitMQ. ## When to Activate - Adding background jobs or async processing to a Django app - Implementing periodic/scheduled tasks - Offloading slow operations (email, PDF generation, API calls) from request cycle - Setting up Celery Beat for cron-like scheduling - Debugging task failures, retries, or queue backlogs - Writing tests for Celery tasks ## Project Setup ### Installation ```bash pip install 'celery[redis]' django-celery-results django-celery-beat ``` ### `celery.py` — App Entrypoint ```python # config/celery.py import os from celery import Celery os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.development') app = Celery('myproject') app.config_from_object('django.conf:settings', namespace='CELERY') app.autodiscover_tasks() # Discovers tasks.py in each INSTALLED_APP @app.task(bind=True, ignore_result=True) def debug_task(self): print(f'Request: {self.request!r}') ``` ```python # config/__init__.py from .celery import app as celery_app __all__ = ('celery_app',) ``` ### Django Settings ```python # config/settings/base.py # Broker (Redis recommended for production) CELERY_BROKER_URL = env('CELERY_BROKER_URL', default='redis://localhost:6379/0') CELERY_RESULT_BACKEND = env('CELERY_RESULT_BACKEND', default='django-db') # Serialization CELERY_ACCEPT_CONTENT = ['json'] CELERY_TASK_SERIALIZER = 'json' CELERY_RESULT_SERIALIZER = 'json' # Task behavior CELERY_TASK_TRACK_STARTED = True CELERY_TASK_TIME_LIMIT = 30 * 60 # Hard limit: 30 min CELERY_TASK_SOFT_TIME_LIMIT = 25 * 60 # Soft limit: sends SoftTimeLimitExceeded CELERY_WORKER_PREFETCH_MULTIPLIER = 1 # Prevent worker hoarding long tasks CELERY_TASK_ACKS_LATE = True # Re-queue on worker crash # Result persistence CELERY_RESULT_EXPIRES = 60 * 60 * 24 # Keep results 24 hours # Beat scheduler (for periodic tasks) CELERY_BEAT_SCHEDULER = 'django_celery_beat.schedulers:DatabaseScheduler' # Installed apps INSTALLED_APPS += [ 'django_celery_results', 'django_celery_beat', ] ``` ### Running Workers ```bash # Start worker (development) celery -A config worker --loglevel=info # Start beat scheduler (periodic tasks) celery -A config beat --loglevel=info --scheduler django_celery_beat.schedulers:DatabaseScheduler # Combined worker + beat (dev only, never production) celery -A config worker --beat --loglevel=info # Production: multiple workers with concurrency celery -A config worker --loglevel=warning --concurrency=4 -Q default,high_priority ``` ## Task Design Patterns ### Basic Task ```python # apps/notifications/tasks.py from celery import shared_task import logging logger = logging.getLogger(__name__) @shared_task(name='notifications.send_welcome_email') def send_welcome_email(user_id: int) -> None: """Send welcome email to newly registered user.""" from apps.users.models import User from apps.notifications.services import EmailService try: user = User.objects.get(pk=user_id) except User.DoesNotExist: logger.warning('send_welcome_email: user %s not found', user_id) return # Idempotent — do not raise, task already impossible to complete EmailService.send_welcome(user) logger.info('Welcome email sent to user %s', user_id) ``` ### Retryable Task ```python @shared_task( bind=True, name='integrations.sync_to_crm', max_retries=5, default_retry_delay=60, # seconds before first retry autoretry_for=(ConnectionError, TimeoutError), retry_backoff=True, # exponential backoff retry_backoff_max=600, # cap at 10 minutes retry_jitter=True, # randomise to avoid thundering herd ) def sync_contact_to_crm(self, contact_id: int) -> dict: """Sync contact to external CRM with retry on transient failures.""" from apps.crm.services import CRMClient try: result = CRMClient().sync(contact_id) return result except CRMClient.RateLimitError as exc: # Specific retry delay from response header raise self.retry(exc=exc, countdown=int(exc.retry_after)) ``` ### Idempotent Task Pattern Design tasks so they can safely run multiple times with the same inputs: ```python @shared_task(name='orders.mark_shipped') def mark_order_shipped(order_id: int, tracking_number: str) -> None: """Mark order as shipped — safe to run multiple times.""" from apps.orders.models import Order updated = Order.objects.filter( pk=order_id, status=Order.Status.PROCESSING, # Guard: only update if not already shipped ).update( status=Order.Status.SHIPPED, tracking_number=tracking_number, ) if not updated: logger.info('mark_order_shipped: order %s already shipped or not found', order_id) ``` ### Task with Soft Time Limit ```python from celery.exceptions import SoftTimeLimitExceeded @shared_task( bind=True, name='reports.generate_pdf', soft_time_limit=120, time_limit=150, ) def generate_pdf_report(self, report_id: int) -> str: """Generate PDF report with graceful timeout handling.""" from apps.reports.services import PDFGenerator try: path = PDFGenerator.build(report_id) return path except SoftTimeLimitExceeded: # Clean up partial files before hard kill PDFGenerator.cleanup(report_id) raise ``` ## Calling Tasks ```python from datetime import timedelta from django.utils import timezone # Fire and forget (async) send_welcome_email.delay(user.pk) # Schedule in the future send_reminder.apply_async(args=[user.pk], countdown=3600) # 1 hour from now [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: evidence-first; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: django-celery, django, celery, async, task, patterns।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: python-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `django-celery`
- `django`
- `celery`
- `async`
- `task`
- `patterns`
- `configuration`
- `design`
- `beat`
- `scheduling`
- `retries`
- `canvas`
- `workflows`
- `monitoring`

### Invocation

```bash
nexus ask "<task>" --role django-celery
nexus prompt --role django-celery
nexus team role django-celery
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `django-celery` | directly affects reliability and user-visible behaviour | documented decision record |
| `django` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `celery` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `async` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `task` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `patterns` | must be verified before promotion to production | audit log or reproducible transcript |
| `configuration` | must be verified before promotion to production | documented decision record |
| `design` | shapes design decisions in skills | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected django-celery, django, celery surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | documented with a pass/fail artefact |
| G2 | safety | measured on a reproducible workload |
| G3 | clarity | no regression versus the established baseline |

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
Primary teams: python-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role django-celery` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as django-celery. Review the current state of django-celery and list the top three risks ordered by task success.

Act as django-celery. Produce a reversible plan to improve django with explicit verification commands and a rollback path.

Act as django-celery. Explain to a newcomer in Bangla and English why celery matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising django-celery without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "django-celery"
nexus vault bundle "django-celery"
nexus routelearn record --task "..." --predicted general --actual django-celery
nexus timeline add --role django-celery --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `django-celery` | design constraint | `django-celery` |
| `django` | design constraint | `django-celery` |
| `celery` | measurement surface | `django-celery` |
| `async` | core concept to verify | `django-celery` |
| `task` | measurement surface | `django-celery` |
| `patterns` | operational boundary | `django-celery` |
| `configuration` | core concept to verify | `django-celery` |
| `design` | review criterion | `django-celery` |

### Search this handbook with the local vault

```bash
nexus vault search "django-celery" --prefix playbooks/roles
nexus vault bundle "django-celery django-celery"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
