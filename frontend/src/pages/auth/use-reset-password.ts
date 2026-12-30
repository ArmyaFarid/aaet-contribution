import { useState } from "react";
import { useTranslation } from "react-i18next";
import { toast } from "@/lib/hooks/use-toast";
import { accountService } from "@/lib/services/api/services/account";
import axios from "axios";

export function useResetPassword() {
    const { t } = useTranslation("auth");
    const [loading, setLoading] = useState(false);
    const [success, setSuccess] = useState(false);

    async function resetPassword(token: string, newPassword: string) {
        setLoading(true);
        try {
            await accountService.resetPassword(token, newPassword);
            setSuccess(true);
            return true;
        } catch (err) {
            const message = axios.isAxiosError(err)
                ? err.response?.status === 422
                    ? t("reset_password.error.password_unchanged")
                    : t("reset_password.error.invalid_or_expired_token")
                : err instanceof Error
                  ? err.message
                  : "";

            toast({
                title: t("reset_password.error.title"),
                description: message,
                variant: "destructive",
            });
            return false;
        } finally {
            setLoading(false);
        }
    }

    return { resetPassword, loading, success };
}
