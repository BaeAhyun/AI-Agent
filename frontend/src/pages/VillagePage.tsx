import { useState } from "react";
import type { Simulation } from "@/api/types";
import { useAgents } from "@/features/agents";
import { useIntervention } from "@/features/interventions";
import { useRound } from "@/features/conversations";
import { useSimulationActions } from "@/features/simulation";

export function VillagePage() {
  const agents = useAgents();
  const actions = useSimulationActions();
  const [simulation, setSimulation] = useState<Simulation>();
  const [error, setError] = useState<string>();
  const round = useRound(simulation?.last_completed_round_id);
  const intervention = useIntervention(simulation?.id);

  async function create() {
    setError(undefined);
    try {
      const value = await actions.create.mutateAsync();
      if (value.status === "created") {
        const planned = await actions.plan.mutateAsync(value.id);
        setSimulation(planned.simulation);
      } else {
        setSimulation(value);
      }
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "시뮬레이션 생성에 실패했습니다.");
    }
  }

  async function advance() {
    if (!simulation) return;
    setError(undefined);
    try {
      const result = await actions.run.mutateAsync(simulation.id);
      setSimulation(result.simulation);
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "시간 진행에 실패했습니다.");
    }
  }

  const busy = actions.create.isPending || actions.plan.isPending || actions.run.isPending;

  return (
    <main className="page">
      <header className="page-heading">
        <div><p className="eyebrow">VILLAGE OBSERVATORY</p><h1>마을 관찰</h1></div>
        <div className="button-row">
          {!simulation && (
            <button disabled={busy} onClick={() => void create()}>
              {busy ? "생성 중..." : "2일 시뮬레이션 생성"}
            </button>
          )}
          {simulation && (
            <button disabled={busy} onClick={() => void advance()}>
              {actions.run.isPending ? "진행 중..." : "30분 진행"}
            </button>
          )}
          {simulation && (
            <button className="secondary" onClick={() => intervention.mutate({
              event_type: "food", payload: { place_id: "cafe" }
            })}>먹이 두기</button>
          )}
        </div>
      </header>
      {error && <p className="error-banner" role="alert">{error}</p>}
      {simulation && (
        <section className="timeline panel">
          <strong>Day {simulation.current_day}</strong>
          <span>Tick {simulation.current_tick}</span>
          <span className={`pill ${simulation.status}`}>{simulation.status}</span>
        </section>
      )}
      <section className="village-grid">
        {agents.data?.map((agent) => (
          <article className="cat-card" key={agent.id}>
            <div className="cat-mark">{agent.name.slice(0, 1)}</div>
            <div><h2>{agent.name}</h2><p>{agent.role}</p><small>{agent.personality}</small></div>
          </article>
        ))}
      </section>
      {round.data && (
        <section className="panel conversation">
          <p className="eyebrow">LATEST ROUND · {round.data.place_id}</p>
          {round.data.messages.map((message) => (
            <p key={message.sequence}><strong>{message.speaker_id}</strong> {message.content}</p>
          ))}
        </section>
      )}
    </main>
  );
}
