import { useQuery } from "@tanstack/react-query";
import { promotionKeys } from "./keys";
import { promotionService } from "./service";

export function usePromotions() {
    return useQuery({ queryKey: promotionKeys.all, queryFn: promotionService.list });
}
