import { useQuery } from "@tanstack/react-query";
import { api } from "@/api/client";
import type { Agent } from "@/api/types";

export function useAgents() {
  return useQuery({ queryKey: ["agents"], queryFn: () => api<Agent[]>("/api/agents") });
}

