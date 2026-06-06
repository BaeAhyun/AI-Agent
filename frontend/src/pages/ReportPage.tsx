import { useState } from "react";
import { useAgents } from "@/features/agents";
import { useReport } from "@/features/reports";

export function ReportPage() {
  const agents = useAgents();
  const [agentId, setAgentId] = useState<string>();
  const report = useReport(agentId);
  return (
    <main className="page">
      <header className="page-heading"><div><p className="eyebrow">AGENT PERSPECTIVE</p><h1>관찰 리포트</h1></div>
        <div className="button-row">
          <select value={agentId ?? ""} onChange={(event) => setAgentId(event.target.value || undefined)}>
            <option value="">고양이 선택</option>
            {agents.data?.map((agent) => <option key={agent.id} value={agent.id}>{agent.name}</option>)}
          </select>
          {agentId && <a className="button" href={`/api/reports/${agentId}?format=markdown&download=true`}>Markdown 다운로드</a>}
          {agentId && <a className="button secondary" href={`/api/reports/${agentId}?format=json&download=true`}>JSON 다운로드</a>}
        </div>
      </header>
      <pre className="panel report-preview">{report.data?.content ?? "Agent를 선택하면 리포트를 생성합니다."}</pre>
    </main>
  );
}

