import { useState } from "react";
import axios from "axios";
import { useQueryClient } from "@tanstack/react-query";
import { useTranslation } from "react-i18next";
import { toast } from "@/lib/hooks/use-toast";
import { accountKeys, accountService, type LoginDTO } from "@/lib/services/api/services/account";
import { clearAuth, setAuthAccount, setAuthToken } from "./atoms";

function getErrorKey(err: unknown) {
    const status = axios.isAxiosError(err) ? err.response?.status : undefined;
    if (status === 400) return "login.error.invalid_credentials";
    if (status === 429) return "login.error.too_many_attempts";
    return "login.error.generic";
}

export function useLogin() {
    const queryClient = useQueryClient();
    const { t } = useTranslation("auth");
    const [loading, setLoading] = useState(false);

    async function login(credentials: LoginDTO) {
        setLoading(true);
        try {
            const { access_token } = await accountService.login(credentials);
            setAuthToken(access_token);

            const account = await accountService.getProfile();
            queryClient.setQueryData(accountKeys.profile(), account);
            setAuthAccount(account);
            return true;
        } catch (err) {
            clearAuth();
            toast({
                title: t("login.error.title"),
                description: t(getErrorKey(err)),
                variant: "destructive",
            });
            return false;
        } finally {
            setLoading(false);
        }
    }

    return { login, loading };
}
