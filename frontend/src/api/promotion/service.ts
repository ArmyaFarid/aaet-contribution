import publicApi from "@/api/public-client";
import { mapPromotionDTO } from "./mappers";
import type { PromotionsPublicDTO } from "./dto";
import type { Promotion } from "./domain";

export const promotionService = {
    list: async (): Promise<Promotion[]> => {
        const { data } = await publicApi.get<PromotionsPublicDTO>("/promotions");
        return data.data.map(mapPromotionDTO);
    },
};
