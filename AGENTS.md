# Instructions for coding agents

These rules apply to every coding agent and to the whole repository.

- Before you change `backend/`, read [backend/AGENTS.md](backend/AGENTS.md).
- Before you change `frontend/`, read [frontend/AGENTS.md](frontend/AGENTS.md).

## Repository

| Path | Content |
|---|---|
| `backend/` | FastAPI, SQLModel, Alembic, PostgreSQL |
| `frontend/` | React, Vite, TypeScript, Tailwind CSS, shadcn/ui |
| Root | Docker Compose, Traefik, monitoring, CI |

[Readme.md](Readme.md) explains how to run the stack. [CONTRIBUTING.md](CONTRIBUTING.md) is the full git workflow.

## Git

- Never commit on, or push to, `dev`, `staging` or `main`.
- Start every change from an up-to-date `dev`, on a new branch: `feat/`, `fix/`, `refactor/`, `test/`, `docs/` or `chore/`, followed by lowercase words with hyphens. Example: `feat/payment-form`.
- Open the pull request (PR) to `dev` and fill in `.github/pull_request_template.md`. One feature or one fix per PR.
- Commit, push or open a PR only when the user asks for it.
- Never merge or approve a PR, bypass a branch rule, or force-push a branch that someone else uses.
- Never discard or overwrite changes that you did not make.

## Commits and PR titles

- Format: `<type>: <description>`, with the same types as the branches. English, imperative, one line. Example: `fix: show the login error message`.
- **Never add a `Co-authored-by` line or a "Generated with" line.** Never name an agent or an AI tool as author in a commit, a PR or the code. CI rejects these lines.
- Use the git identity already configured. Never change it.

## Code

- Make the smallest change that solves the request. No extra feature, option or abstraction "for later".
- Read the neighbouring files first and follow their structure, names and style.
- Do not refactor, reformat or rename code outside the request. Mention the problem instead.
- Remove the imports, variables and files that your change made unused. Leave other dead code alone.
- Do not add a dependency without the user's agreement.
- Write code, comments and documentation in English. Write the text shown to users in French.
- Comment only when the reason is not obvious from the code. No commented-out code.
- If a request is ambiguous and a wrong guess costs real work, ask before you code.

## Security

- This repository is public. Never commit or print a password, a key, a token or the content of an `.env` file.
- Add each new environment variable to `.env.example` or `secrets/*.example`, with a placeholder value.
- Validate input on both the client and the server.

## Before you finish

1. Run the checks listed in the `AGENTS.md` of each side you changed.
2. If you changed a compose file, run `docker compose -f <file> config --quiet`.
3. Update [PROJECT_STATUS.md](PROJECT_STATUS.md) in the same change, including for documentation and infrastructure work. Refresh affected sections and add one dated progress entry per task with the outcome, checks and remaining gaps. Fold edits to the report itself into that entry.
4. Report which checks you ran, their result, and what you did not check.
