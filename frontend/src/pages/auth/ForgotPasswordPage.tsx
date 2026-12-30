import { Button } from "@/components/ui/button";
import { Form } from "@/components/ui/form";
import { zodResolver } from "@hookform/resolvers/zod";
import { useForm } from "react-hook-form";
import { useTranslation } from "react-i18next";
import { Link } from "react-router-dom";
import { z } from "zod";
import { AuthLayout } from "./components/AuthLayout";
import { InputField } from "./components/InputField";
import { useForgotPassword } from "./use-forgot-password";

const forgotPasswordSchema = z.object({
    email: z.string().trim().email("E-mail invalide").max(255),
});

type ForgotPasswordFormValues = z.infer<typeof forgotPasswordSchema>;

export function ForgotPasswordPage() {
    const { t } = useTranslation("auth");
    const { requestReset, loading, sent } = useForgotPassword();

    const form = useForm<ForgotPasswordFormValues>({
        resolver: zodResolver(forgotPasswordSchema),
        defaultValues: { email: "" },
    });

    return (
        <AuthLayout title={t("forgot_password.title")} subtitle={t("forgot_password.subtitle")}>
            {sent ? (
                <p className="text-sm">{t("forgot_password.sent_message")}</p>
            ) : (
                <Form {...form}>
                    <form
                        onSubmit={form.handleSubmit(({ email }) => requestReset(email))}
                        className="space-y-4"
                    >
                        <InputField
                            control={form.control}
                            name="email"
                            label={t("fields.email")}
                            type="email"
                            autoComplete="email"
                        />
                        <Button type="submit" disabled={loading} className="w-full">
                            {loading ? t("forgot_password.loading") : t("forgot_password.submit")}
                        </Button>
                    </form>
                </Form>
            )}
            <p className="text-sm">
                <Link to="/login" className="underline">
                    {t("forgot_password.back_to_login")}
                </Link>
            </p>
        </AuthLayout>
    );
}
