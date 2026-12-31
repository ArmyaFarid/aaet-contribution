# Contributing

## Rules

- Never push to `dev`, `staging` or `main`. Every change goes through a pull request (PR).
- Always start a branch from an up-to-date `dev`.
- A PR needs a green `ci` check and the approval of 1 approver. The approvers are listed in [.github/CODEOWNERS](.github/CODEOWNERS).
- You cannot approve your own PR.
- A new commit cancels the previous approval.
- Never commit a password, a key or an `.env` file. This repository is public.

GitHub enforces these rules. One exception: the repository admin can merge a PR without an approval. The `ci` check stays mandatory, and direct pushes stay blocked for everyone.

## Branches

| Branch | Role | Receives PRs from | Merge method |
|---|---|---|---|
| `dev` | Integration, default branch | Work branches | Squash |
| `staging` | Testing before release | `dev` only | Merge commit |
| `main` | Production | `staging` only | Merge commit |

Name work branches `<type>/<short-description>`, in lowercase with hyphens:

| Type | Use | Example |
|---|---|---|
| `feat/` | New feature | `feat/payment-form` |
| `fix/` | Bug fix | `fix/login-error-message` |
| `refactor/` | Code change with the same behaviour | `refactor/account-service` |
| `test/` | Tests only | `test/password-recovery` |
| `docs/` | Documentation only | `docs/setup-steps` |
| `chore/` | Tooling, dependencies, configuration | `chore/update-vite` |

## Work on a change

1. Update `dev` and create your branch:

   ```bash
   git switch dev
   git pull
   git switch -c feat/payment-form
   ```

2. Commit your work:

   ```bash
   git add <files>
   git commit -m "feat: add the payment form"
   ```

3. Run the checks for the side you changed:

   ```bash
   # backend, with the stack running
   (cd backend && uv run bash scripts/lint.sh)
   docker compose -f docker-compose.local.yml exec backend bash scripts/tests-start.sh

   # frontend
   (cd frontend && npx prettier --check . && npm run build)
   ```

4. Push the branch and open the PR to `dev`:

   ```bash
   git push -u origin feat/payment-form
   gh pr create --base dev
   ```

5. GitHub asks the approvers for a review. Answer every comment and resolve the conversations.
6. When the PR is approved and `ci` is green, select **Squash and merge**. GitHub deletes the remote branch.
7. Clean up your copy:

   ```bash
   git switch dev
   git pull
   git branch -D feat/payment-form
   ```

Keep PRs small: one feature or one fix each.

## Commit messages and PR titles

Use `<type>: <description>`, with the same types as the branches:

```
feat: add the payment form
fix: show the login error message
```

The PR title becomes the commit message on `dev`.

Do not add `Co-authored-by` or "Generated with" lines to commits, PR titles or PR descriptions: CI rejects them. If a PR holds commits from several people, GitHub can add `Co-authored-by` lines when you squash. Delete them in the merge box.

## Coding agents

The rules for coding agents are in [AGENTS.md](AGENTS.md), [backend/AGENTS.md](backend/AGENTS.md) and [frontend/AGENTS.md](frontend/AGENTS.md). Change the rules there: the `CLAUDE.md` files only import them. You are responsible for the code that an agent writes for you: read it before you open the PR.

## Update your branch from `dev`

Update when you need something merged in `dev`, or when GitHub reports a conflict:

```bash
git fetch origin
git merge origin/dev
```

`dev` contains only reviewed changes. You never receive a teammate's unfinished branch.

## Frontend and backend in parallel

1. Agree on the API contract first: routes, fields and error codes. Write it in the issue.
2. Work on separate branches, for example `feat/payment-api` in `backend/` and `feat/payment-form` in `frontend/`.
3. Merge the backend PR first.
4. Update the frontend branch from `dev`, test against the real API, then merge the frontend PR.

If one person does both sides of a small feature, use one branch and one PR.

To keep two branches open at the same time, give the second one its own folder:

```bash
git worktree add ../aaet-contribution-payment -b feat/payment-api origin/dev
git worktree remove ../aaet-contribution-payment   # when finished
```

The new folder needs its own `.env` files. Run only one Docker stack at a time: the ports are shared.

## Database migrations

Commit each migration with its model change. Update your branch from `dev` before you generate a migration.

If `alembic heads` lists two heads after an update:

1. Undo your migration in your local database: `alembic downgrade <revision before yours>`.
2. Delete your migration file. Never edit or delete one that is already in `dev`.
3. Run `alembic upgrade head`, then generate your migration again.

## Release

1. Open a PR from `dev` to `staging`:

   ```bash
   gh pr create --base staging --head dev --title "chore: release to staging"
   ```

2. Select **Create a merge commit**. Test the result on `staging`.
3. Open a PR from `staging` to `main`:

   ```bash
   gh pr create --base main --head staging --title "chore: release to production"
   ```

4. Select **Create a merge commit**.

An urgent fix follows the same path: `fix/` branch, `dev`, `staging`, `main`.
