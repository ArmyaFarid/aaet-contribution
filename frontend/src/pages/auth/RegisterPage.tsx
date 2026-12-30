import { Button } from "@/components/ui/button";
import { Form } from "@/components/ui/form";
import { zodResolver } from "@hookform/resolvers/zod";
import { useForm } from "react-hook-form";
import { useTranslation } from "react-i18next";
import { Link, useNavigate } from "react-router-dom";
import { z } from "zod";
import { usePromotions } from "@/lib/services/api/services/promotion";
import { useSchools } from "@/lib/services/api/services/school";
import { AuthLayout } from "./components/AuthLayout";
import { InputField } from "./components/InputField";
import { SelectField } from "./components/SelectField";
import { useLogin } from "./use-login";
import { useOptionsErrorToast } from "./use-options-error-toast";
import { useRegister } from "./use-register";

const nameSchema = z.string().trim().min(2, "Minimum 2 caractères").max(255);

const registerSchema = z
    .object({
        firstName: nameSchema,
        lastName: nameSchema,
        phone: z
            .string()
            .refine((v) => /^\+?\d{8,15}$/.test(v.replace(/[\s().-]/g, "")), "Téléphone invalide"),
        email: z.string().trim().email("E-mail invalide").max(255),
        matricule: z.string().trim().min(1, "Matricule requis").max(50, "Maximum 50 caractères"),
        password: z.string().min(8, "Minimum 8 caractères").max(128, "Maximum 128 caractères"),
        confirmPassword: z.string(),
        schoolId: z.string().min(1, "École requise"),
        promotionId: z.string().min(1, "Promotion requise"),
    })
    .refine((data) => data.password === data.confirmPassword, {
        path: ["confirmPassword"],
        message: "Les mots de passe ne correspondent pas",
    });

type RegisterFormValues = z.infer<typeof registerSchema>;

export function RegisterPage() {
    const { t } = useTranslation("auth");
    const navigate = useNavigate();
    const { register, loading: registering } = useRegister();
    const { login, loading: loggingIn } = useLogin();
    const loading = registering || loggingIn;
    const schools = useSchools();
    const promotions = usePromotions();
    useOptionsErrorToast(schools.isError || promotions.isError, () => {
        schools.refetch();
        promotions.refetch();
    });

    const form = useForm<RegisterFormValues>({
        resolver: zodResolver(registerSchema),
        defaultValues: {
            firstName: "",
            lastName: "",
            phone: "",
            email: "",
            matricule: "",
            password: "",
            confirmPassword: "",
            schoolId: "",
            promotionId: "",
        },
    });
    const { control } = form;

    async function onSubmit(values: RegisterFormValues) {
        const registered = await register(values, ({ field, message }) =>
            form.setError(field, { message }, { shouldFocus: true }),
        );
        if (!registered) return;
        const { schoolId, matricule, password } = values;
        const loggedIn = await login({ schoolId, matricule, password });
        navigate(loggedIn ? "/" : "/login", { replace: true });
    }

    return (
        <AuthLayout title={t("register.title")}>
            <Form {...form}>
                <form onSubmit={form.handleSubmit(onSubmit)} className="space-y-4">
                    <InputField
                        control={control}
                        name="firstName"
                        label={t("fields.first_name")}
                        autoComplete="given-name"
                    />
                    <InputField
                        control={control}
                        name="lastName"
                        label={t("fields.last_name")}
                        autoComplete="family-name"
                    />
                    <InputField
                        control={control}
                        name="phone"
                        label={t("fields.phone")}
                        type="tel"
                        autoComplete="tel"
                    />
                    <InputField
                        control={control}
                        name="email"
                        label={t("fields.email")}
                        type="email"
                        autoComplete="email"
                    />
                    <SelectField
                        control={control}
                        name="schoolId"
                        label={t("fields.school")}
                        options={(schools.data ?? []).map(({ id, name }) => ({
                            value: id,
                            label: name,
                        }))}
                    />
                    <SelectField
                        control={control}
                        name="promotionId"
                        label={t("fields.promotion")}
                        options={(promotions.data ?? []).map(({ id, name, year }) => ({
                            value: id,
                            label: `${name} (${year})`,
                        }))}
                    />
                    <InputField
                        control={control}
                        name="matricule"
                        label={t("fields.matricule")}
                        autoComplete="username"
                    />
                    <InputField
                        control={control}
                        name="password"
                        label={t("fields.password")}
                        type="password"
                        autoComplete="new-password"
                    />
                    <InputField
                        control={control}
                        name="confirmPassword"
                        label={t("fields.confirm_password")}
                        type="password"
                        autoComplete="new-password"
                    />
                    <Button type="submit" disabled={loading} className="w-full">
                        {loading ? t("register.loading") : t("register.submit")}
                    </Button>
                </form>
            </Form>
            <p className="text-sm">
                {t("register.already_have_account")}{" "}
                <Link to="/login" className="underline">
                    {t("register.login")}
                </Link>
            </p>
        </AuthLayout>
    );
}
