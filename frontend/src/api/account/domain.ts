import type { Promotion } from "../promotion/domain";
import type { School } from "../school/domain";

export type Role = "contributor" | "manager";

export interface Member {
    id: string;
    matricule: string;
    firstName: string;
    lastName: string;
    phone: string;
    email: string;
    school: School;
    promotion: Promotion;
}

export interface Account {
    id: string;
    createdAt: Date;
    member: Member;
    roles: Role[];
}
