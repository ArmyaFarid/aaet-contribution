# AAET Contribution - Frontend

React 18, Vite, TypeScript, Tailwind CSS and shadcn/ui. The stack runs from the infra repository: see its `Readme.md`.

The design is the neutral shadcn/ui default. Change the tokens in `src/index.css`.

## Commands

```bash
npm install
npm run dev
npm run build
```

## API service generation

`npm run api:gen` creates `src/lib/services/api/services/<resource>/`. Fill in the `TODO` fields: the build fails until the mappers use them.
