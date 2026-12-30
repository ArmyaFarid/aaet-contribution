import { useQuery } from "@tanstack/react-query";
import { schoolKeys } from "./keys";
import { schoolService } from "./service";

export function useSchools() {
    return useQuery({ queryKey: schoolKeys.all, queryFn: schoolService.list });
}
