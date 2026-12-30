import type { SchoolPublicDTO } from "./dto";
import type { School } from "./domain";

export function mapSchoolDTO(dto: SchoolPublicDTO): School {
    return { id: dto.id, code: dto.code, name: dto.name };
}
