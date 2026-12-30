export interface SchoolPublicDTO {
    id: string;
    code: string;
    name: string;
}

export interface SchoolsPublicDTO {
    data: SchoolPublicDTO[];
    count: number;
}
