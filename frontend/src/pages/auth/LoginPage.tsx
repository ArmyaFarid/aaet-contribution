import { Button } from "@/components/ui/button";
import { Form } from "@/components/ui/form";
import { zodResolver } from "@hookform/resolvers/zod";
import { useForm } from "react-hook-form";
import { useTranslation } from "react-i18next";
import { Link, Navigate } from "react-router-dom";
import { z } from "zod";
import { AuthLayout } from "./components/AuthLayout";
import { InputField } from "./components/InputField";
import { useAccount } from "./use-account";
import { useLogin } from "./use-login";

const loginSchema = z.object({
    email: z.string().trim().email("E-mail invalide").max(255, "Maximum 255 caractères"),
    password: z.string().min(1, "Mot de passe requis").max(128, "Maximum 128 caractères"),
});

type LoginFormValues = z.infer<typeof loginSchema>;

export function LoginPage() {
    const { t } = useTranslation("auth");
    const account = useAccount();
    const { login, loading } = useLogin();

    const form = useForm<LoginFormValues>({
        resolver: zodResolver(loginSchema),
        defaultValues: { email: "", password: "" },
    });

    if (account) return <Navigate to="/" replace />;

    return (
        <AuthLayout title={t("login.title")}>
            <Form {...form}>
                <form onSubmit={form.handleSubmit(login)} className="space-y-4">
                    <InputField
                        control={form.control}
                        name="email"
                        label={t("fields.email")}
                        type="email"
                        autoComplete="username"
                    />
                    <InputField
                        control={form.control}
                        name="password"
                        label={t("fields.password")}
                        type="password"
                        autoComplete="current-password"
                    />
                    <Button type="submit" disabled={loading} className="w-full">
                        {loading ? t("login.loading") : t("login.submit")}
                    </Button>
                </form>
            </Form>
            <p className="text-sm">
                <Link to="/forgot-password" className="underline">
                    {t("forgot_password.title")}
                </Link>
            </p>
            <p className="text-sm">
                {t("login.no_account")}{" "}
                <Link to="/register" className="underline">
                    {t("login.register")}
                </Link>
            </p>
        </AuthLayout>
    );
}
