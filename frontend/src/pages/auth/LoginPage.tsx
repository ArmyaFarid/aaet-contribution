import { useEffect } from "react";
import { Button } from "@/components/ui/button";
import { Form } from "@/components/ui/form";
import { zodResolver } from "@hookform/resolvers/zod";
import { useForm } from "react-hook-form";
import { useTranslation } from "react-i18next";
import { Link, Navigate } from "react-router-dom";
import { z } from "zod";
import { useSchools } from "@/lib/services/api/services/school";
import { AuthLayout } from "./components/AuthLayout";
import { InputField } from "./components/InputField";
import { SelectField } from "./components/SelectField";
import { useAccount } from "./use-account";
import { useLogin } from "./use-login";
import { useOptionsErrorToast } from "./use-options-error-toast";

const loginSchema = z.object({
    schoolId: z.string().min(1, "École requise"),
    matricule: z.string().trim().min(1, "Matricule requis").max(50, "Maximum 50 caractères"),
    password: z.string().min(1, "Mot de passe requis").max(128, "Maximum 128 caractères"),
});

type LoginFormValues = z.infer<typeof loginSchema>;

export function LoginPage() {
    const { t } = useTranslation("auth");
    const account = useAccount();
    const { login, loading } = useLogin();
    const { data: schools = [], isError, refetch } = useSchools();
    useOptionsErrorToast(isError, refetch);

    const form = useForm<LoginFormValues>({
        resolver: zodResolver(loginSchema),
        defaultValues: { schoolId: "", matricule: "", password: "" },
    });

    const onlySchoolId = schools.length === 1 ? schools[0].id : null;
    useEffect(() => {
        if (onlySchoolId) form.setValue("schoolId", onlySchoolId);
    }, [onlySchoolId, form]);

    if (account) return <Navigate to="/" replace />;

    return (
        <AuthLayout title={t("login.title")}>
            <Form {...form}>
                <form onSubmit={form.handleSubmit(login)} className="space-y-4">
                    {onlySchoolId ? null : (
                        <SelectField
                            control={form.control}
                            name="schoolId"
                            label={t("fields.school")}
                            options={schools.map(({ id, name }) => ({ value: id, label: name }))}
                        />
                    )}
                    <InputField
                        control={form.control}
                        name="matricule"
                        label={t("fields.matricule")}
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
