import { useQuery } from "@tanstack/react-query";
import { api } from "@/api/client";
import type { Round } from "@/api/types";

export function useRound(roundId?: number) {
  return useQuery({
    queryKey: ["round", roundId],
    queryFn: () => api<Round>(`/api/rounds/${roundId}`),
    enabled: roundId !== undefined
  });
}

