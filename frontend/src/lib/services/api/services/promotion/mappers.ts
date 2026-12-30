import type { PromotionPublicDTO } from "./dto";
import type { Promotion } from "./domain";

export function mapPromotionDTO(dto: PromotionPublicDTO): Promotion {
    return { id: dto.id, name: dto.name, year: dto.year };
}
