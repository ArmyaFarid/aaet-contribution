# AAET Contribution - Frontend

React 18, Vite, TypeScript, Tailwind CSS and shadcn/ui. The stack runs from the repository root: see the root [Readme.md](../Readme.md). Contribution rules are in [CONTRIBUTING.md](../CONTRIBUTING.md).

The design is the neutral shadcn/ui default. Change the tokens in `src/index.css`.

## Commands

Run these from `frontend/`:

```bash
npm install
npm run dev
npm run build
```

## API service generation

`npm run api:gen` creates `src/api/<resource>/`. Fill in the `TODO` fields: the build fails until the mappers use them.
