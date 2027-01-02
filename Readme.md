# AAET Contribution

See [Project status and progress](PROJECT_STATUS.md) for implemented features, architecture, open decisions and recent changes.

## Getting Started

### Prerequisites
- Docker Desktop installed and running
- [mkcert](https://github.com/FiloSottile/mkcert) for local HTTPS certificates

### Clone the repo
```bash
git clone https://github.com/ArmyaFarid/aaet-contribution.git
cd aaet-contribution
```

| Folder | Content |
|---|---|
| `backend/` | FastAPI application. See `backend/README.md` |
| `frontend/` | React application. See `frontend/README.md` |
| Root | Docker Compose, Traefik, monitoring |

### Local hostnames

The stack serves the frontend and API on separate hostnames, matching production. Point both at your machine.

**macOS / Linux:**
```bash
echo "127.0.0.1 aaet-contribution.test api.aaet-contribution.test" | sudo tee -a /etc/hosts
```

**Windows** — open `C:\Windows\System32\drivers\etc\hosts` in an Administrator text editor and add:
```
127.0.0.1 aaet-contribution.test api.aaet-contribution.test
```

### HTTPS certificates

Each developer generates their own certificates. `mkcert` creates a local certificate authority that your machine trusts, so browsers accept the certs without warnings.

**macOS:**
```bash
brew install mkcert nss
mkcert -install
mkdir -p certs
mkcert -cert-file certs/local.crt -key-file certs/local.key "aaet-contribution.test" "*.aaet-contribution.test"
```

**Windows** (Administrator PowerShell):
```powershell
choco install mkcert
mkcert -install
mkdir certs
mkcert -cert-file certs/local.crt -key-file certs/local.key "aaet-contribution.test" "*.aaet-contribution.test"
```

`certs/` is gitignored — never commit these files. The CA private key can sign certificates for any domain, so it stays on your machine only.

### Setup environment

```bash
cp .env.example .env
cp secrets/.app.env.example secrets/.app.env
cp secrets/.db.env.example secrets/.db.env
```

Set `SECRET_KEY` in `secrets/.app.env`. The Postgres credentials in `secrets/.app.env` must match `postgres-pga/init.sql`.

### Run the stack
```bash
docker compose -f docker-compose.dev.yml watch
```

To run without certificates or custom hostnames, use the HTTP stack on http://localhost:

```bash
docker compose -f docker-compose.local.yml up --build
```

### Initialize the database

Apply the migrations and seed the school, the promotion and the roles. The script is safe to run again.

```bash
docker compose -f docker-compose.dev.yml exec backend bash scripts/prestart.sh
```

### Access

| Service | URL |
|---|---|
| Frontend | https://aaet-contribution.test |
| API | https://api.aaet-contribution.test |
| API docs | https://api.aaet-contribution.test/docs |
| Traefik dashboard | http://localhost:8080 |
| pgAdmin | http://localhost:8887 |
| Grafana | http://localhost:3000 |
| Prometheus | http://localhost:9090 |
| Mailpit | http://localhost:8025 |

### Accounts

No account is seeded. Create one at `/register`: the role is always `contributor`.

Assign the `manager` role in the database:

```sql
INSERT INTO account_role (account_id, role_id, assigned_at)
SELECT a.id, r.id, now()
FROM account a
JOIN member m ON m.id = a.member_id
JOIN school s ON s.id = m.school_id
CROSS JOIN role r
WHERE s.code = 'PMK' AND m.matricule = '<MATRICULE>' AND r.name = 'manager';
```

Grafana defaults to `admin` / `admin` on first login.

---

## Conventions

### API routes — no trailing slash

All backend routes are declared without a trailing slash, and the frontend calls them the same way:

```python
@router.get("")             # collection
@router.get("/{id}")        # item
@router.post("/upload")     # action
```

A mismatch causes FastAPI to issue a `307` redirect. Same-origin this is merely wasteful; cross-origin the redirect carries no CORS headers and the browser blocks the request, which surfaces as a misleading "No 'Access-Control-Allow-Origin' header" error. On file uploads it corrupts the request body.

`redirect_slashes=False` is set on the app so mismatches fail as a clear 404 during development rather than silently redirecting.

### Database migrations

Migration files are code — always generate and commit them alongside model changes:

```bash
docker compose -f docker-compose.dev.yml exec backend alembic revision --autogenerate -m "describe the change"
docker compose -f docker-compose.dev.yml exec backend alembic upgrade head
git add backend/app/alembic/versions/
```

Before generating a migration, merge `dev` into your branch. Migrations created from a stale base produce duplicate heads and conflicting DDL that other developers then have to untangle.

### API URL

`docker-entrypoint.sh` writes `API_URL` into `/config.js` when the frontend container starts. After changing `API_URL` in `.env`, recreate the container:

```bash
docker compose -f docker-compose.dev.yml up -d frontend
```

---

## Contributing

Never push to `dev`, `staging` or `main`: every change goes through a pull request. Read [CONTRIBUTING.md](CONTRIBUTING.md) before your first change.
