import { useAtomValue } from "jotai";
import { accountAtom } from "./atoms";

export function useAccount() {
    return useAtomValue(accountAtom);
}
