# Backend instructions for coding agents

Read the root [AGENTS.md](../AGENTS.md) first: its git, commit and security rules apply here. Commands and folders are described in [README.md](README.md).

## Layers

Calls go in one direction: `app/api/routes/` → `app/services/` → `app/cruds/` → `app/models/`.

| Layer | Does | Does not |
|---|---|---|
| `api/routes/` | HTTP: parameters, dependencies, status codes, rate limits | Contain SQL queries |
| `services/` | Business rules in a `<Name>Service(session)` class, raises `HTTPException` | Read the HTTP request |
| `cruds/` | Database queries, one file per entity | Raise `HTTPException` |
| `models/` | SQLModel tables | Serve as request or response body |
| `schemas/` | Request and response bodies | |
| `core/` | Settings, database, security, logging, rate limiter | |

A route can call a crud directly when there is no business rule. Example: `app/api/routes/schools.py`.

## Add a resource

1. Model in `app/models/<name>.py`. Export it in `app/models/__init__.py`, or Alembic does not see it.
2. Alembic migration.
3. Schemas in `app/schemas/<name>.py`.
4. Queries in `app/cruds/<name>.py`. Export them in `app/cruds/__init__.py`.
5. Service in `app/services/<name>.py`, only if there are business rules.
6. Router in `app/api/routes/<name>s.py`. Include it in `app/api/main.py`.
7. Tests in `tests/api/routes/test_<name>s.py`.

## Style

- Type everything: mypy runs in strict mode. Use `X | None`, `list[X]` and `Annotated`.
- Get the session and the account from `SessionDep` and `CurrentAccount` (`app/api/deps.py`).
- Crud functions take keyword-only arguments: `def get_schools(*, session: Session) -> list[School]`. Import the package and call `cruds.get_schools(...)`.
- Request and response schemas inherit from `BaseSchema`: `snake_case` in Python, `camelCase` in JSON.
- Name responses `SchoolPublic`, and `SchoolsPublic` with `data` and `count` for a list. Declare them with `response_model`.
- Reuse the input types in `app/schemas/fields.py` (`Email`, `Phone`, `Password`...). They normalise values. Add a type there when several schemas need it.
- Declare routes without a trailing slash: `@router.get("")`, not `@router.get("/")`.
- Give each route a short docstring: it appears in the API documentation.
- Use UUID primary keys and timezone-aware dates (`get_datetime_utc` in `app/models/base.py`).
- Read configuration from `settings` (`app/core/config.py`), never from `os.environ`.
- Use the logger, never `print`.

## Errors

- Write error messages in English. The frontend translates them.
- When the frontend must tell errors apart, return `{"code": ..., "message": ...}` as `detail`.
- Let the database decide uniqueness: name the constraint in the model, catch `IntegrityError`, and return 409. Example: `AccountService.signup` in `app/services/account.py`. Do not check first with a query: two simultaneous requests would both pass.

## Security

- Hash passwords with `get_password_hash`. Never return or log a password, a hash or a token.
- Return the same answer for every login failure, and the same answer for known and unknown emails in password recovery.
- Never accept a role from the client. Sign-up always gives `contributor`.
- Keep the rate limits on public routes that check or send something.

## Migrations

- Generate the migration with Alembic, read it, and commit it with the model change.
- Update your branch from `dev` before you generate it. There must be only one head.
- Never edit or delete a migration that is already in `dev`.
- Seed data belongs in `init_db` (`app/core/db.py`) and must be safe to run again.

## Tests

- Test each new behaviour through the API with the `client` and `db` fixtures (`tests/conftest.py`). Each test is rolled back.
- For a bug, write a test that reproduces it first.
- Put shared helpers in `tests/utils/`. Name tests after the behaviour: `test_login_refuses_inactive`.
- Never weaken or delete a test to make it pass.

## Checks

From the repository root, with the stack running. The container holds a copy of the code, so rebuild it first, or the commands run on old code:

```bash
docker compose -f docker-compose.local.yml up -d --build backend
docker compose -f docker-compose.local.yml exec backend alembic revision --autogenerate -m "describe the change"  # only if a model changed
docker compose -f docker-compose.local.yml exec backend alembic upgrade head
docker compose -f docker-compose.local.yml exec backend alembic check
docker compose -f docker-compose.local.yml exec backend bash scripts/tests-start.sh
```

From `backend/`:

```bash
uv run bash scripts/format.sh
uv run bash scripts/lint.sh
```

Add a dependency with `uv add`, and commit `uv.lock`.
