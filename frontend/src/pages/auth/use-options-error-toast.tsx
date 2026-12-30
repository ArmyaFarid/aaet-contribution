import { useEffect } from "react";
import { ToastAction } from "@/components/ui/toast";
import { useTranslation } from "react-i18next";
import { toast } from "@/lib/hooks/use-toast";

export function useOptionsErrorToast(isError: boolean, retry: () => void) {
    const { t } = useTranslation("auth");

    useEffect(() => {
        if (!isError) return;
        toast({
            title: t("options.error.title"),
            description: t("options.error.description"),
            variant: "destructive",
            action: (
                <ToastAction altText={t("options.error.retry")} onClick={retry}>
                    {t("options.error.retry")}
                </ToastAction>
            ),
        });
    }, [isError]); // eslint-disable-line react-hooks/exhaustive-deps
}
