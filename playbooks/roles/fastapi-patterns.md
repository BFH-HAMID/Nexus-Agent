# fastapi-patterns

> Role ID: `fastapi-patterns` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

FastAPI best practices covering project structure, Pydantic v2 schemas, dependency injection, async handlers, authentication, authorization, transactional service layers, and testing with httpx and pytest. Use when building or reviewing FastAPI apps — Pydantic schemas, dependencies, async handlers, auth, or tests. # FastAPI Patterns Modern, production-grade FastAPI development: project layout, Pydantic v2 schemas, dependency injection, async patterns, auth, transactional service methods, and testing. ## Project Structure ```text my_app/ |-- app/ | |-- main.py # App factory, lifespan, middleware | |-- config.py # Settings via pydantic-settings | |-- dependencies.py # Shared FastAPI dependencies | |-- database.py # SQLAlchemy engine + session | |-- routers/ | | `-- users.py | |-- models/ # SQLAlchemy ORM models | | `-- user.py | |-- schemas/ # Pydantic request/response schemas | | `-- user.py | `-- services/ # Business logic layer | `-- user_service.py |-- tests/ | |-- conftest.py | `-- test_users.py |-- pyproject.toml `-- .env ``` --- ## App Factory and Lifespan ```python # app/main.py from contextlib import asynccontextmanager from fastapi import FastAPI from fastapi.middleware.cors import CORSMiddleware from app.config import settings from app.database import engine, Base from app.routers import users @asynccontextmanager async def lifespan(app: FastAPI): # Automatically create tables on startup for ease of use in dev/demo environments. # For strict production applications, manage schemas via Alembic migrations instead. async with engine.begin() as conn: await conn.run_sync(Base.metadata.create_all) yield # Shutdown: close pooled resources. await engine.dispose() def create_app() -> FastAPI: app = FastAPI( title=settings.app_name, version=settings.app_version, lifespan=lifespan, ) app.add_middleware( CORSMiddleware, allow_origins=settings.allowed_origins, allow_credentials=settings.allow_credentials, allow_methods=settings.allowed_methods, allow_headers=settings.allowed_headers, ) app.include_router(users.router, prefix="/users", tags=["users"]) return app app = create_app() ``` --- ## Configuration with pydantic-settings ```python # app/config.py from pydantic_settings import BaseSettings, SettingsConfigDict class Settings(BaseSettings): model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8") app_name: str = "My App" app_version: str = "0.1.0" debug: bool = False database_url: str secret_key: str algorithm: str = "HS256" access_token_expire_minutes: int = 30 # Pydantic-settings v2 safely evaluates mutable list literals directly allowed_origins: list[str] = ["http://localhost:3000"] allowed_methods: list[str] = ["GET", "POST", "PATCH", "DELETE", "OPTIONS"] allowed_headers: list[str] = ["Authorization", "Content-Type"] allow_credentials: bool = True settings = Settings() ``` --- ## Pydantic Schemas (v2) ```python # app/schemas/user.py from datetime import datetime from pydantic import BaseModel, EmailStr, Field, model_validator class UserBase(BaseModel): email: EmailStr username: str = Field(min_length=3, max_length=50) class UserCreate(UserBase): password: str = Field(min_length=8) password_confirm: str @model_validator(mode="after") def passwords_match(self) -> "UserCreate": if self.password != self.password_confirm: raise ValueError("Passwords do not match") return self class UserUpdate(BaseModel): username: str | None = Field(default=None, min_length=3, max_length=50) email: EmailStr | None = None class UserResponse(UserBase): id: int is_active: bool created_at: datetime model_config = {"from_attributes": True} class UserListResponse(BaseModel): total: int items: list[UserResponse] ``` --- ## Dependency Injection ```python # app/dependencies.py from typing import Annotated, AsyncGenerator from fastapi import Depends, HTTPException, status from fastapi.security import OAuth2PasswordBearer from jose import JWTError, jwt from sqlalchemy.ext.asyncio import AsyncSession from app.config import settings from app.database import AsyncSessionLocal from app.models.user import User oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/users/token") async def get_db() -> AsyncGenerator[AsyncSession, None]: async with AsyncSessionLocal() as session: try: yield session except Exception: await session.rollback() raise async def get_current_user( token: Annotated[str, Depends(oauth2_scheme)], db: Annotated[AsyncSession, Depends(get_db)], ) -> User: credentials_exception = HTTPException( status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate credentials", headers={"WWW-Authenticate": "Bearer"}, ) try: payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm]) subject = payload.get("sub") if subject is None: raise credentials_exception user_id = int(subject) except (JWTError, TypeError, ValueError): raise credentials_exception user = await db.get(User, user_id) if user is None: raise credentials_exception return user async def get_current_active_user( current_user: Annotated[User, Depends(get_current_user)], ) -> User: if not current_user.is_active: raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Inactive user") return current_user DbDep = Annotated[AsyncSession, Depends(get_db)] CurrentUserDep = Annotated[User, Depends(get_current_user)] ActiveUserDep = Annotated[User, Depends(get_current_active_user)] ``` --- [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: pragmatic; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: fastapi-patterns, fastapi, practices, covering, project, structure।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: full-stack-product-engineering-team, python-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `fastapi-patterns`
- `fastapi`
- `practices`
- `covering`
- `project`
- `structure`
- `pydantic`
- `schemas`
- `dependency`
- `injection`
- `async`
- `handlers`
- `authentication`
- `authorization`

### Invocation

```bash
nexus ask "<task>" --role fastapi-patterns
nexus prompt --role fastapi-patterns
nexus team role fastapi-patterns
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `fastapi-patterns` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `fastapi` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `practices` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `covering` | a common source of silent regressions when changed | documented decision record |
| `project` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `structure` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `pydantic` | shapes design decisions in skills | configuration diff and validation output |
| `schemas` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected fastapi-patterns, fastapi, practices surface and its owners.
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
| G2 | safety | within the team's error budget and SLO |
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
Primary teams: full-stack-product-engineering-team, python-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role fastapi-patterns` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as fastapi-patterns. Review the current state of fastapi-patterns and list the top three risks ordered by task success.

Act as fastapi-patterns. Produce a reversible plan to improve fastapi with explicit verification commands and a rollback path.

Act as fastapi-patterns. Explain to a newcomer in Bangla and English why practices matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising fastapi-patterns without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "fastapi-patterns"
nexus vault bundle "fastapi-patterns"
nexus routelearn record --task "..." --predicted general --actual fastapi-patterns
nexus timeline add --role fastapi-patterns --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `fastapi-patterns` | design constraint | `fastapi-patterns` |
| `fastapi` | design constraint | `fastapi-patterns` |
| `practices` | measurement surface | `fastapi-patterns` |
| `covering` | operational boundary | `fastapi-patterns` |
| `project` | measurement surface | `fastapi-patterns` |
| `structure` | core concept to verify | `fastapi-patterns` |
| `pydantic` | operational boundary | `fastapi-patterns` |
| `schemas` | core concept to verify | `fastapi-patterns` |

### Search this handbook with the local vault

```bash
nexus vault search "fastapi-patterns" --prefix playbooks/roles
nexus vault bundle "fastapi-patterns fastapi-patterns"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
