import publicApi from "@/api/public-client";
import { mapSchoolDTO } from "./mappers";
import type { SchoolsPublicDTO } from "./dto";
import type { School } from "./domain";

export const schoolService = {
    list: async (): Promise<School[]> => {
        const { data } = await publicApi.get<SchoolsPublicDTO>("/schools");
        return data.data.map(mapSchoolDTO);
    },
};
