import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import path from "path";

export default defineConfig({
    server: {
        host: true,
        allowedHosts: true,
    },
    plugins: [
        react(),
        {
            name: "inject-config-script",
            transformIndexHtml(html) {
                return html.replace("<head>", '<head>\n    <script src="/config.js"></script>');
            },
        },
    ],
    resolve: {
        alias: {
            "@": path.resolve(__dirname, "./src"),
        },
    },
});
