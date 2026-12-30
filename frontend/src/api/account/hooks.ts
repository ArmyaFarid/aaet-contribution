import { useQuery } from "@tanstack/react-query";
import { accountKeys } from "./keys";
import { accountService } from "./service";

export function useCurrentAccount() {
    return useQuery({ queryKey: accountKeys.profile(), queryFn: accountService.getProfile });
}
