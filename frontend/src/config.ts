declare global {
    interface Window {
        // Written by docker-entrypoint.sh into /config.js when the container starts
        __CONFIG__?: { apiUrl?: string };
    }
}

export const baseAPIURL = window.__CONFIG__?.apiUrl ?? "http://localhost/api/v1";
