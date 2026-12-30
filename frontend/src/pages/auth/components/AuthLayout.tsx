import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";

interface AuthLayoutProps {
    title: string;
    subtitle?: string;
    children: React.ReactNode;
}

export function AuthLayout({ title, subtitle, children }: AuthLayoutProps) {
    return (
        <main className="flex min-h-dvh items-center justify-center p-4">
            <Card className="w-full max-w-md">
                <CardHeader>
                    <CardTitle role="heading" aria-level={1}>
                        {title}
                    </CardTitle>
                    {subtitle ? <CardDescription>{subtitle}</CardDescription> : null}
                </CardHeader>
                <CardContent className="space-y-4">{children}</CardContent>
            </Card>
        </main>
    );
}
