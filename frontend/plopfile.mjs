// plopfile.mjs
import { execSync } from "node:child_process";

const SERVICES_ROOT = "src/lib/services/api/services";

function pluralize(word) {
    if (/[^aeiou]y$/i.test(word)) return word.replace(/y$/i, "ies");
    if (/(s|x|z|ch|sh)$/i.test(word)) return word + "es";
    return word + "s";
}

export default function (plop) {
    plop.setHelper("pluralize", (name) => pluralize(name));
    plop.setHelper("pascalPlural", (name) => pluralize(plop.getHelper("pascalCase")(name)));
    plop.setHelper("camelPlural", (name) => pluralize(plop.getHelper("camelCase")(name)));

    plop.setGenerator("resource", {
        description: "Scaffold a full API resource",
        prompts: [
            {
                type: "input",
                name: "name",
                message: "Resource name (singular, kebab-case, e.g. work-session-break):",
                validate: (v) => /^[a-z][a-z0-9-]*$/.test(v) || "Use lowercase kebab-case",
            },
            {
                type: "confirm",
                name: "lifecycle",
                message: "Include start/end lifecycle actions?",
                default: false,
            },
        ],
        actions: (data) => {
            const kebab = plop.getHelper("kebabCase")(data.name);
            const dir = `${SERVICES_ROOT}/${kebab}`;
            const files = ["dto", "domain", "mappers", "service", "keys", "hooks", "index"];

            const addActions = files.map((file) => ({
                type: "add",
                path: `${dir}/${file}.ts`,
                templateFile: `plop-templates/${file}.ts.hbs`,
            }));

            const formatAction = () => {
                execSync(`npx prettier --write "${dir}/**/*.ts"`, { stdio: "inherit" });
                return `formatted ${dir}`;
            };

            return [...addActions, formatAction];
        },
    });
}
