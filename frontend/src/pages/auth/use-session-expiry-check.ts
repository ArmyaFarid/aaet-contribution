import { useEffect } from "react";
import { useLocation } from "react-router-dom";
import { useAtomValue } from "jotai";
import { clearAuth, isTokenValid, tokenAtom } from "./atoms";

export function useSessionExpiryCheck() {
    const token = useAtomValue(tokenAtom);
    const { pathname } = useLocation();

    useEffect(() => {
        if (token && !isTokenValid(token)) {
            clearAuth();
        }
    }, [pathname, token]);
}
