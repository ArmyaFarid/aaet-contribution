export interface PromotionPublicDTO {
    id: string;
    name: string;
    year: number;
}

export interface PromotionsPublicDTO {
    data: PromotionPublicDTO[];
    count: number;
}
