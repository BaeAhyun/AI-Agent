import { useMutation, useQueryClient } from "@tanstack/react-query";
import { api } from "@/api/client";
import type { Simulation } from "@/api/types";

interface JobResult {
  job_id: string;
  status: string;
  simulation: Simulation;
}

export function useSimulationActions() {
  const queryClient = useQueryClient();
  const refresh = () => queryClient.invalidateQueries({ queryKey: ["simulation"] });
  return {
    create: useMutation({
      mutationFn: () => api<Simulation>("/api/simulations", { method: "POST" }),
      onSuccess: refresh
    }),
    plan: useMutation({
      mutationFn: (id: string) => api<JobResult>(`/api/simulations/${id}/plan`, { method: "POST" }),
      onSuccess: refresh
    }),
    run: useMutation({
      mutationFn: (id: string) => api<JobResult>(`/api/simulations/${id}/run`, { method: "POST" }),
      onSuccess: refresh
    }),
    pause: useMutation({
      mutationFn: (id: string) => api<Simulation>(`/api/simulations/${id}/pause`, { method: "POST" }),
      onSuccess: refresh
    })
  };
}

