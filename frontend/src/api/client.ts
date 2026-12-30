import axios from "axios";
import { getDefaultStore } from "jotai";
import { clearAuth, isTokenValid, tokenAtom } from "@/pages/auth/atoms";
import { baseAPIURL } from "@/config.ts";

const api = axios.create({
    baseURL: baseAPIURL,
    headers: { "Content-Type": "application/json" },
});

let isRedirecting = false;

function logoutToLogin() {
    clearAuth();
    const onLoginPage = window.location.pathname === "/login";
    if (!onLoginPage && !isRedirecting) {
        isRedirecting = true;
        window.location.href = "/login";
    }
}

api.interceptors.request.use((config) => {
    const store = getDefaultStore();
    const token = store.get(tokenAtom);
    if (token) {
        if (!isTokenValid(token)) {
            logoutToLogin();
            return Promise.reject(new axios.CanceledError("Session expired"));
        }
        config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
});

api.interceptors.response.use(
    (response) => response,
    (error) => {
        if (error.response?.status === 401) {
            // invalid or expired token
            logoutToLogin();
            return Promise.reject(error);
        }

        return Promise.reject(error);
    },
);

export default api;
