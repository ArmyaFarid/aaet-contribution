import axios from "axios";
import { baseAPIURL } from "@/config.ts";

// For non authenticated user
// No auth header, no 401 redirect when user has not session
const publicApi = axios.create({
    baseURL: baseAPIURL,
    headers: { "Content-Type": "application/json" },
});

export default publicApi;
