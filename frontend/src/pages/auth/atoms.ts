import { atom, getDefaultStore } from "jotai";
import type { Account } from "@/api/account/domain";
import queryClient from "@/queryClient";

const TOKEN_KEY = "aaet-contribution:token";
const ACCOUNT_KEY = "aaet-contribution:account";

export const accountAtom = atom<Account | null>(null);
export const tokenAtom = atom<string | null>(null);

export function isTokenValid(token: string): boolean {
    try {
        const payload = JSON.parse(atob(token.split(".")[1]));
        return payload.exp * 1000 > Date.now();
    } catch {
        return false;
    }
}

export function setAuthToken(token: string) {
    getDefaultStore().set(tokenAtom, token);
    localStorage.setItem(TOKEN_KEY, token);
}

export function setAuthAccount(account: Account) {
    getDefaultStore().set(accountAtom, account);
    localStorage.setItem(ACCOUNT_KEY, JSON.stringify(account));
}

export function clearAuth() {
    const store = getDefaultStore();
    store.set(accountAtom, null);
    store.set(tokenAtom, null);
    localStorage.removeItem(TOKEN_KEY);
    localStorage.removeItem(ACCOUNT_KEY);
    queryClient.clear();
}

export function initAuth() {
    const store = getDefaultStore();
    const token = localStorage.getItem(TOKEN_KEY);
    const storedAccount = localStorage.getItem(ACCOUNT_KEY);

    if (token && storedAccount && isTokenValid(token)) {
        try {
            const account = JSON.parse(storedAccount) as Account;
            store.set(accountAtom, { ...account, createdAt: new Date(account.createdAt) });
            store.set(tokenAtom, token);
        } catch {
            clearAuth();
        }
    } else {
        clearAuth();
    }

    // Sign out every open tab together
    window.addEventListener("storage", (event) => {
        if (event.key === TOKEN_KEY && event.newValue === null) {
            clearAuth();
            window.location.href = "/login";
        }
    });
}
