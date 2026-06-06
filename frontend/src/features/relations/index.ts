import { useQuery } from "@tanstack/react-query";
import { api } from "@/api/client";
import type { Relation } from "@/api/types";

export function useRelations(observerId?: string) {
  const query = observerId ? `?observer_id=${encodeURIComponent(observerId)}` : "";
  return useQuery({
    queryKey: ["relations", observerId],
    queryFn: () => api<Relation[]>(`/api/relations${query}`)
  });
}

