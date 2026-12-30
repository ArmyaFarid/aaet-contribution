import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { QueryClientProvider } from "@tanstack/react-query";
import "@/i18n";
import "./index.css";
import App from "./App";
import { initAuth } from "@/pages/auth/atoms";
import queryClient from "@/queryClient";

initAuth();

createRoot(document.getElementById("root")!).render(
    <StrictMode>
        <QueryClientProvider client={queryClient}>
            <App />
        </QueryClientProvider>
    </StrictMode>,
);
