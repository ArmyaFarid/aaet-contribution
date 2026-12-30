import { useState } from "react";
import axios from "axios";
import { useTranslation } from "react-i18next";
import { toast } from "@/lib/hooks/use-toast";
import {
    accountService,
    type AccountSignupDTO,
    type SignupConflictCode,
} from "@/lib/services/api/services/account";

export interface FieldConflict {
    field: "matricule" | "phone" | "email";
    message: string;
}

const CONFLICT_FIELDS: Record<SignupConflictCode, FieldConflict["field"]> = {
    matricule_taken: "matricule",
    phone_taken: "phone",
    email_taken: "email",
};

export function useRegister() {
    const { t } = useTranslation("auth");
    const [loading, setLoading] = useState(false);

    async function register(
        values: AccountSignupDTO,
        onConflict: (conflict: FieldConflict) => void,
    ) {
        setLoading(true);
        try {
            await accountService.signup(values);
            return true;
        } catch (err) {
            const response = axios.isAxiosError(err) ? err.response : undefined;
            let message = t("register.error.generic");
            if (response?.status === 409) {
                const code = response.data.detail.code as SignupConflictCode;
                message = t(`register.error.${code}`);
                onConflict({ field: CONFLICT_FIELDS[code], message });
            }
            toast({
                title: t("register.error.title"),
                description: message,
                variant: "destructive",
            });
            return false;
        } finally {
            setLoading(false);
        }
    }

    return { register, loading };
}
