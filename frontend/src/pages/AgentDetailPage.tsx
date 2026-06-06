import { useQuery } from "@tanstack/react-query";
import { useParams } from "react-router-dom";
import { api } from "@/api/client";
import type { Agent, Memory, Plan, Relation } from "@/api/types";

interface AgentDetail extends Agent {
  plans: Plan[];
  memories: Memory[];
  relations: Relation[];
}

export function AgentDetailPage() {
  const { agentId } = useParams();
  const detail = useQuery({
    queryKey: ["agent", agentId],
    queryFn: () => api<AgentDetail>(`/api/agents/${agentId}`),
    enabled: Boolean(agentId)
  });
  const agent = detail.data;
  if (!agent) return <main className="page"><p>Agent를 불러오는 중입니다.</p></main>;
  return (
    <main className="page">
      <section className="hero compact"><p className="eyebrow">AGENT PROFILE</p><h1>{agent.name}</h1><p>{agent.personality}</p></section>
      <section className="detail-grid">
        <article className="panel"><h2>계획</h2>{agent.plans.map((plan, index) => <p key={index}>Day {plan.day} · {plan.place_id} · {plan.purpose}</p>)}</article>
        <article className="panel"><h2>내가 아는 사실</h2>{agent.memories.map((memory) => <p key={memory.id}><strong>{memory.owner_id}</strong> {memory.fact}</p>)}</article>
        <article className="panel"><h2>방향성 관계</h2>{agent.relations.map((relation) => <p key={`${relation.target_id}-${relation.day}`}>{relation.target_id}: 친밀 {relation.affinity} / 경계 {relation.caution}</p>)}</article>
      </section>
    </main>
  );
}

