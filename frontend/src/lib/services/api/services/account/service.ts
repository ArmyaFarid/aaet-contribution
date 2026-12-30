import api from "@/lib/services/api/axios";
import publicApi from "@/lib/services/api/publicApi";
import { mapAccountDTO } from "./mappers";
import type {
    AccountPublicDTO,
    AccountSignupDTO,
    LoginDTO,
    LoginResponseDTO,
    MessageDTO,
} from "./dto";
import type { Account } from "./domain";

export const accountService = {
    signup: async (dto: AccountSignupDTO): Promise<Account> => {
        const { data } = await publicApi.post<AccountPublicDTO>("/accounts/signup", dto);
        return mapAccountDTO(data);
    },

    login: async (dto: LoginDTO): Promise<LoginResponseDTO> => {
        const { data } = await publicApi.post<LoginResponseDTO>("/login/access-token", dto);
        return data;
    },

    getProfile: async (): Promise<Account> => {
        const { data } = await api.get<AccountPublicDTO>("/accounts/profile");
        return mapAccountDTO(data);
    },

    requestPasswordReset: async (email: string): Promise<MessageDTO> => {
        const { data } = await publicApi.post<MessageDTO>("/password-recovery", { email });
        return data;
    },

    resetPassword: async (token: string, newPassword: string): Promise<MessageDTO> => {
        const { data } = await publicApi.post<MessageDTO>("/reset-password", {
            token,
            newPassword,
        });
        return data;
    },
};
