# AAET Contribution — Project status and progress

AAET Contribution currently lets members register, sign in and recover access
through a French-language web application. The signed-in page greets the
member and offers sign-out. The repository has no contribution ledger,
payment workflow or financial dashboard yet.

Use the [setup guide](Readme.md) to run the stack and the
[contribution guide](CONTRIBUTING.md) for the development workflow.

## Current status

“Implemented” means the behavior exists in the source. The [progress log](#progress-log)
records what was actually checked. “Configured” means the repository contains
the setup files. Live operation requires separate verification.

| Area | Status | What users or operators can do |
|---|---|---|
| Registration | Implemented | Select a school and promotion, create a contributor account and sign in automatically. |
| Authentication | Implemented | Sign in by email, retrieve the current profile, restore a session and sign out across tabs. |
| Password recovery | Implemented | Request an email and choose a new password through a time-limited link. |
| Schools and promotions | Read-only API | Load registration options. No administration screens exist. |
| Roles | Partial | Accounts can hold multiple roles. Manager assignment requires database access. No manager-only actions exist. |
| Member administration | Missing | No directory, membership approval or account management interface. |
| Homepage | Placeholder | Show a personalized greeting and sign-out button. |
| Contributions and payments | Missing | No amounts due, payment recording, validation, receipts or financial reporting. |
| Automated checks | Partial | Backend tests and CI exist. Frontend checks cover formatting and compilation. There is no frontend test runner. |
| Deployment and monitoring | Configured | Compose definitions, metrics, logs and dashboards are present. Production operation remains unverified. |

## How the application works

### Member records and access

The [initial migration](backend/app/alembic/versions/4d06801bcf79_initial_account_models.py)
defines six tables. The distinction between a member and an account matters
when deciding how to record contributions for people who have never signed in.

| Table | Purpose and constraints |
|---|---|
| `school` | School with a unique code. |
| `promotion` | Cohort identified by a name and year. There is no direct school relationship. |
| `member` | Person linked to one school and one promotion. Email and phone are globally unique. A matricule is unique within a school. |
| `account` | Login credentials and access status. Each member can have at most one account. |
| `role` | Defines `contributor` and `manager`. |
| `account_role` | Records when an account received a role. Each account and role pair is unique. |

[Database initialization](backend/app/core/db.py) seeds PMK, the 2014
“Promo regionalisation” cohort and both roles. It creates no accounts.

### User journeys and API

The [frontend router](frontend/src/router/index.tsx) exposes four public pages
and protects `/`. The [backend router](backend/app/api/main.py) groups the
following endpoints under `/api/v1` by default.

| Page or caller | API requests | Behavior |
|---|---|---|
| `/register` | `GET /schools`, `GET /promotions`, `POST /accounts/signup` | Validate input, check reference records and create the member, account and contributor assignment in one transaction. Duplicate values produce field-specific conflicts. |
| `/login` | `POST /login/access-token` | Check credentials and both active flags, then issue a bearer token. |
| `/` and sign-in | `GET /accounts/profile` | Retrieve the signed-in member, school, promotion and roles. |
| `/forgot-password` | `POST /password-recovery` | Return the same message for known and unknown addresses. Send mail in the background when eligible and configured. |
| `/reset-password` | `POST /reset-password` | Verify the link against the current password hash. Changing the password invalidates the link. |
| Health probe | `GET /utils/health-check` | Confirm the API responds. Database and Redis readiness are unchecked. |

The [login routes](backend/app/api/routes/login.py) limit failed sign-ins
to five per minute and twenty per hour per IP and email pair. Recovery
requests are limited to three per hour per IP. Passwords use Argon2 with
bcrypt upgrade support. Default lifetimes are 24 hours for access and
15 minutes for reset links.

The [browser session](frontend/src/pages/auth/atoms.ts) persists the profile
and access token in local storage. The authenticated client clears the session
on HTTP 401. Changing a password does not explicitly revoke existing access tokens.

### Code organization

- **Backend.** FastAPI routes delegate business decisions to services and
  PostgreSQL queries to CRUD functions using SQLModel. Simple reads may call
  CRUD functions directly. Pydantic schemas define the HTTP contract.
  Alembic manages schema changes. See [backend conventions](backend/AGENTS.md).
- **Frontend.** React, Vite and TypeScript organize screens by feature.
  Axios services exchange DTOs with the API. Mappers convert responses to
  domain types. React Query manages server data and Jotai holds shared
  session state. Forms use React Hook Form and Zod. Tailwind, shadcn/ui
  and French translations provide the interface. See [frontend conventions](frontend/AGENTS.md).
- **Deployment.** Traefik routes browser traffic. The frontend reads the API
  URL from runtime configuration. [Local Compose](docker-compose.local.yml)
  uses HTTP and [development Compose](docker-compose.dev.yml) uses HTTPS.
  [Default Compose](docker-compose.yml) uses production builds with supporting
  services. [Production Compose](docker-compose.prod.yml) expects separately
  provided PostgreSQL and email services. Confirm external TLS routing and
  migration execution before deployment.
- **Operations.** Redis shares rate-limit counters. Mailpit captures development
  email. Prometheus collects API and host metrics. Promtail forwards logs to
  Loki. Grafana provides dashboards. Sentry is optional outside local development.
- **Quality.** [Backend tests](backend/tests/) cover registration, authentication,
  recovery, reference data and startup. Fixtures roll back database changes and
  isolate rate limits. [CI](.github/workflows/ci.yml) checks branch policy,
  backend linting and types, migrations, tests, frontend formatting and build,
  and Compose configuration according to the affected paths and target branch.

## Open decisions and suggested next steps

These are proposals for discussion. No delivery dates or business rules have been agreed here.

1. **Membership.** Decide whether self-registration is sufficient or membership
   requires verification. Confirm whether each promotion belongs to a school.
2. **Permissions.** Define what managers can see, approve and change. Enforce
   those decisions in the API and test both allowed and denied operations.
3. **Contributions.** Decide who owes what, how often, and how partial payments,
   corrections and outstanding balances work. Agree on payment channels,
   evidence, validation and record ownership before designing tables.
4. **User workflows.** Once those rules are agreed, prioritize a contributor's
   payment history and a manager's review workflow. Define reporting needs
   with the people who will use the reports.
5. **Release readiness.** Review session storage and revocation, align phone
   normalization across clients and server, add browser coverage and verify
   backup restoration, monitoring, email delivery and deployment.

## Progress log

For every change, including documentation and infrastructure, refresh the
affected sections above and add one entry below, newest first. Group related
edits from the same task. Record the date, outcome, checks and remaining gaps.
Keep earlier entries as history. Never include credentials or personal data.

### 2027-01-01 — Establish the project baseline

- **Outcome.** Reviewed the application at `0bcff9e`, recorded the current
  feature set and open decisions, linked this report from the README and
  added update reminders to the agent instructions and pull request checklist.
- **Checks.** Compared frontend service calls with backend routes and the data
  models with the initial migration. All four Compose files passed
  `docker compose -f <file> config --quiet`. Checked local report links and
  Markdown whitespace.
- **Unverified.** No backend test run, live migration, frontend build, browser
  walkthrough, email delivery, monitoring or production deployment check.
