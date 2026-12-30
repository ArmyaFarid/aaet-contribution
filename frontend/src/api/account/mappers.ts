import { mapPromotionDTO } from "../promotion/mappers";
import { mapSchoolDTO } from "../school/mappers";
import type { AccountPublicDTO } from "./dto";
import type { Account } from "./domain";

export function mapAccountDTO(dto: AccountPublicDTO): Account {
    const { member } = dto;
    return {
        id: dto.id,
        createdAt: new Date(dto.createdAt),
        member: {
            id: member.id,
            matricule: member.matricule,
            firstName: member.firstName,
            lastName: member.lastName,
            phone: member.phone,
            email: member.email,
            school: mapSchoolDTO(member.school),
            promotion: mapPromotionDTO(member.promotion),
        },
        roles: dto.roles,
    };
}
