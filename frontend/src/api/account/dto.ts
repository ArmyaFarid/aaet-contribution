import type { PromotionPublicDTO } from "../promotion/dto";
import type { SchoolPublicDTO } from "../school/dto";

export interface AccountPublicDTO {
    id: string;
    createdAt: string;
    member: {
        id: string;
        matricule: string;
        firstName: string;
        lastName: string;
        phone: string;
        email: string;
        school: SchoolPublicDTO;
        promotion: PromotionPublicDTO;
    };
    roles: ("contributor" | "manager")[];
}

export interface AccountSignupDTO {
    firstName: string;
    lastName: string;
    phone: string;
    email: string;
    matricule: string;
    password: string;
    confirmPassword: string;
    schoolId: string;
    promotionId: string;
}

export type SignupConflictCode = "matricule_taken" | "phone_taken" | "email_taken";

export interface LoginDTO {
    schoolId: string;
    matricule: string;
    password: string;
}

export interface LoginResponseDTO {
    access_token: string;
}

export interface MessageDTO {
    message: string;
}
