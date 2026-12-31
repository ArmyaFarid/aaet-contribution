# Frontend instructions for coding agents

Read the root [AGENTS.md](../AGENTS.md) first: its git, commit and security rules apply here.

## Structure

| Path                     | Content                                                                       |
| ------------------------ | ----------------------------------------------------------------------------- |
| `src/api/<resource>/`    | API calls for one backend resource                                            |
| `src/pages/<feature>/`   | Pages of a feature, with their `components/`, `use-*.ts` hooks and `atoms.ts` |
| `src/components/ui/`     | shadcn/ui components only                                                     |
| `src/hooks/`, `src/lib/` | Code shared by several features                                               |
| `src/i18n/locales/fr/`   | Text shown to users, one file per feature                                     |
| `src/router/index.tsx`   | Routes. Pages for signed-in users go under `ProtectedRoute`                   |

Keep a component or a hook in its feature folder until a second feature needs it.

## API layer

- Create a resource with `npm run api:gen`. It writes `dto.ts`, `domain.ts`, `mappers.ts`, `service.ts`, `keys.ts`, `hooks.ts` and `index.ts` in `src/api/<resource>/`. Complete the `TODO` fields and delete the operations that the API does not have.
- DTO types match the JSON of the backend. Mappers convert them to domain types, for example dates to `Date`. Components use domain types.
- Use `api` (`src/api/client.ts`) for signed-in calls and `publicApi` (`src/api/public-client.ts`) for the others.
- Only services call axios. Components use hooks.
- Read data with React Query hooks in `hooks.ts`, with query keys from `keys.ts`. Never fetch in a `useEffect`.
- After a mutation, invalidate the keys that it changes.
- Write URLs without a trailing slash.

## Components

- Function components with a named export: `export function LoginPage() {}`. No class components, no default export for components.
- Declare props as an `interface` named `<Component>Props`, just above the component.
- Render conditions with a ternary: `{isOpen ? <Panel /> : null}`, not `{isOpen && <Panel />}`.
- In a `.map()`, use `<Fragment key={...}>` when you need a fragment.
- Use arrow functions for callbacks.
- Keep files under about 300 lines. Extract a component or a hook beyond that.

| Item                   | Name                   | Example           |
| ---------------------- | ---------------------- | ----------------- |
| Page or component file | `PascalCase.tsx`       | `LoginPage.tsx`   |
| Hook file              | `use-<name>.ts`        | `use-login.ts`    |
| Folder                 | lowercase with hyphens | `src/pages/auth/` |
| Atom                   | `Atom` suffix          | `accountAtom`     |

## State

- Use `useState` by default, one call per concern. Use `useReducer` only for complex transitions.
- React Query owns server data. Do not copy it into other state, except the session in `src/pages/auth/atoms.ts`.
- Use Jotai only for client state shared by several components. Put atoms in the `atoms.ts` of the feature and read them through a small hook, like `use-account.ts`. No `Provider`.
- Give each `useEffect` its dependency array, and a cleanup function for listeners and subscriptions.

## Forms, loading and errors

- Use React Hook Form with Zod. Declare the schema above the component and infer the type with `z.infer`.
- Use the shadcn `Form` components. `InputField` and `SelectField` in `src/pages/auth/components/` show the pattern.
- Keep the limits of the Zod schema equal to those of the backend schema.
- Put the submit logic in a hook that returns the action and `loading`, like `use-login.ts`.
- While loading, disable the button and change its text.
- Show request errors in a toast (`src/hooks/use-toast.ts`), not in a paragraph. Field errors go under the field with `FormMessage`.

## Text

- Show text through `t()`, with keys in `src/i18n/locales/fr/`. Register a new file in `src/i18n/index.ts`.
- Zod messages are written in French directly in the schema.

## Style

- Style with Tailwind CSS. Merge conditional classes with `cn()` (`src/lib/utils.ts`). No CSS-in-JS. Use `style={{}}` only for values computed at runtime.
- Use the shadcn components and the color tokens of `src/index.css`. Do not hard-code colors.
- Take icons from `lucide-react`.
- Import with the `@/` alias, or `./` inside the same folder.
- Order imports: React, UI components, libraries, hooks, utilities and types, feature components.
- Use `interface` for objects and props, `type` for unions and aliases. No `any`.
- Prettier sets the format: 4 spaces, double quotes, trailing commas.

## Checks

From `frontend/`:

```bash
npx prettier --write <changed files>
npx prettier --check .
npm run build
```

There is no test runner yet. Check the screen in a browser, and say so if you could not.
