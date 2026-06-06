import { useMutation } from "@tanstack/react-query";
import { api } from "@/api/client";

export function useIntervention(simulationId?: string) {
  return useMutation({
    mutationFn: (payload: { event_type: string; payload?: object; affected_agent_ids?: string[] }) =>
      api(`/api/simulations/${simulationId}/events`, {
        method: "POST",
        body: JSON.stringify(payload)
      })
  });
}

