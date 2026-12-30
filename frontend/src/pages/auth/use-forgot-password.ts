import { useState } from "react";
import { useTranslation } from "react-i18next";
import { toast } from "@/lib/hooks/use-toast";
import { accountService } from "@/lib/services/api/services/account";
import axios from "axios";

export function useForgotPassword() {
    const { t } = useTranslation("auth");
    const [loading, setLoading] = useState(false);
    const [sent, setSent] = useState(false);

    async function requestReset(email: string) {
        setLoading(true);
        try {
            await accountService.requestPasswordReset(email);
            setSent(true);
            return true;
        } catch (err) {
            const message = axios.isAxiosError(err)
                ? t("forgot_password.error.generic")
                : err instanceof Error
                  ? err.message
                  : "";
            toast({
                title: t("forgot_password.error.title"),
                description: message,
                variant: "destructive",
            });
            return false;
        } finally {
            setLoading(false);
        }
    }
    return { requestReset, loading, sent };
}
