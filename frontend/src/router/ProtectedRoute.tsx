import { Navigate, Outlet } from "react-router-dom";
import { useAccount } from "@/pages/auth/use-account";
import { useSessionExpiryCheck } from "@/pages/auth/use-session-expiry-check";

export function ProtectedRoute() {
    useSessionExpiryCheck();
    const account = useAccount();

    return account ? <Outlet /> : <Navigate to="/login" replace />;
}
