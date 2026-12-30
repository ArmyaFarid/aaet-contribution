import { Button } from "@/components/ui/button";
import { useTranslation } from "react-i18next";
import { useCurrentAccount } from "@/lib/services/api/services/account";
import { clearAuth } from "@/pages/auth/atoms";

// Placeholder: replace with the first real page of the app
export function HomePage() {
    const { t } = useTranslation("home");
    const { data: account } = useCurrentAccount();

    return (
        <main className="space-y-4 p-8">
            <h1 className="text-2xl font-semibold">
                {account
                    ? t("welcome", {
                          firstName: account.member.firstName,
                          lastName: account.member.lastName,
                      })
                    : t("loading")}
            </h1>
            <Button variant="outline" onClick={clearAuth}>
                {t("logout")}
            </Button>
        </main>
    );
}
