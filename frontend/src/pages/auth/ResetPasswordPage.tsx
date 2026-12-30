import { useEffect, useState } from "react";
import { Button } from "@/components/ui/button";
import { Form } from "@/components/ui/form";
import { zodResolver } from "@hookform/resolvers/zod";
import { useForm } from "react-hook-form";
import { useTranslation } from "react-i18next";
import { Link, Navigate, useSearchParams } from "react-router-dom";
import { z } from "zod";
import { AuthLayout } from "./components/AuthLayout";
import { InputField } from "./components/InputField";
import { useResetPassword } from "./use-reset-password";

const resetPasswordSchema = z
    .object({
        newPassword: z.string().min(8, "Minimum 8 caractères").max(128, "Maximum 128 caractères"),
        confirmPassword: z.string(),
    })
    .refine((data) => data.newPassword === data.confirmPassword, {
        path: ["confirmPassword"],
        message: "Les mots de passe ne correspondent pas",
    });

type ResetPasswordFormValues = z.infer<typeof resetPasswordSchema>;

export function ResetPasswordPage() {
    const { t } = useTranslation("auth");
    const [searchParams] = useSearchParams();
    const [token] = useState(() => searchParams.get("token"));
    const { resetPassword, loading, success } = useResetPassword();

    // Keep the token out of the address bar and the history
    useEffect(() => {
        window.history.replaceState({}, "", "/reset-password");
    }, []);

    const form = useForm<ResetPasswordFormValues>({
        resolver: zodResolver(resetPasswordSchema),
        defaultValues: { newPassword: "", confirmPassword: "" },
    });

    if (!token) return <Navigate to="/forgot-password" replace />;

    return (
        <AuthLayout title={t("reset_password.title")}>
            {success ? (
                <p className="text-sm">{t("reset_password.success")}</p>
            ) : (
                <Form {...form}>
                    <form
                        onSubmit={form.handleSubmit(({ newPassword }) =>
                            resetPassword(token, newPassword),
                        )}
                        className="space-y-4"
                    >
                        <InputField
                            control={form.control}
                            name="newPassword"
                            label={t("reset_password.new_password")}
                            type="password"
                            autoComplete="new-password"
                        />
                        <InputField
                            control={form.control}
                            name="confirmPassword"
                            label={t("fields.confirm_password")}
                            type="password"
                            autoComplete="new-password"
                        />
                        <Button type="submit" disabled={loading} className="w-full">
                            {loading ? t("reset_password.loading") : t("reset_password.submit")}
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
