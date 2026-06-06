import { useState } from "react";
import { useAgents } from "@/features/agents";
import { useRelations } from "@/features/relations";

export function RelationsPage() {
  const agents = useAgents();
  const [observer, setObserver] = useState<string>();
  const relations = useRelations(observer);
  return (
    <main className="page">
      <header className="page-heading"><div><p className="eyebrow">DIRECTED RELATIONS</p><h1>관계 지도</h1></div>
        <select value={observer ?? ""} onChange={(event) => setObserver(event.target.value || undefined)}>
          <option value="">전체 관찰자</option>
          {agents.data?.map((agent) => <option key={agent.id} value={agent.id}>{agent.name}</option>)}
        </select>
      </header>
      <section className="relation-list">
        {relations.data?.map((relation) => (
          <article className="panel relation-card" key={`${relation.observer_id}-${relation.target_id}-${relation.day}`}>
            <h2>{relation.observer_id} → {relation.target_id}</h2>
            <p>Day {relation.day}</p>
            <div className="meters"><Meter label="친밀도" value={relation.affinity}/><Meter label="경계도" value={relation.caution}/></div>
            <p>{relation.reflection || "아직 회고가 없습니다."}</p>
          </article>
        ))}
      </section>
    </main>
  );
}

function Meter({ label, value }: { label: string; value: number }) {
  return <label>{label}<span className="meter"><i style={{ width: `${value}%` }}/></span><b>{value}</b></label>;
}

