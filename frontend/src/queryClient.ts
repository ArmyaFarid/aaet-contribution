import { QueryClient } from "@tanstack/react-query";
import axios from "axios";

const queryClient = new QueryClient({
    defaultOptions: {
        queries: {
            refetchOnWindowFocus: false, // Avoid refetching on focus
            staleTime: 5 * 60 * 1000, // 5 minutes stale time
            retry: (failureCount, error) => {
                if (axios.isAxiosError(error) && error.response?.status === 401) {
                    return false;
                }
                return failureCount < 3;
            },
        },
    },
});

export default queryClient;
