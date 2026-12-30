# AAET Contribution - Backend

FastAPI, SQLModel, Alembic and PostgreSQL. Dependencies are managed with [uv](https://docs.astral.sh/uv/). The stack runs from the repository root: see the root [Readme.md](../Readme.md). Contribution rules are in [CONTRIBUTING.md](../CONTRIBUTING.md).

## Structure

| Path | Content |
|---|---|
| `app/api/routes/` | HTTP routes |
| `app/services/` | Business rules |
| `app/cruds/` | Database queries |
| `app/models/` | SQLModel tables. Import each new model in `app/models/__init__.py` |
| `app/schemas/` | Request and response schemas (camelCase in JSON) |
| `app/core/` | Settings, database, security, logging, rate limiter |

## Commands

Run these from the repository root:

```bash
docker compose -f docker-compose.dev.yml exec backend bash scripts/prestart.sh     # migrate and seed
docker compose -f docker-compose.dev.yml exec backend bash scripts/tests-start.sh  # tests and coverage
```

Tests need a migrated database. Each test runs in a transaction that is rolled back.

Run these from `backend/`:

```bash
uv sync
uv run bash scripts/lint.sh
uv run bash scripts/format.sh
```

## Email templates

Sources are in `app/email-templates/src/`. Rebuild after a change:

```bash
npx mjml@4 app/email-templates/src/reset_password.mjml -o app/email-templates/build/reset_password.html
```
