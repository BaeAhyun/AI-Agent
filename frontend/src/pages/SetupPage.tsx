import { useTranslation } from "react-i18next";
import { useHealth } from "@/features/health";

export function SetupPage() {
  const { i18n } = useTranslation();
  const health = useHealth();

  function changeLanguage(language: "ko" | "en") {
    localStorage.setItem("myoyeon-language", language);
    void i18n.changeLanguage(language);
  }

  return (
    <main className="page">
      <section className="hero">
        <p className="eyebrow">LOCAL-FIRST SIMULATION</p>
        <h1>고양이 마을의 관계를 관찰하세요.</h1>
        <p>대화와 기억은 로컬 SQLite에 저장되고 추론은 로컬 Ollama에서 실행됩니다.</p>
      </section>
      <section className="panel status-grid">
        <Status label="Backend" value={health.data?.backend ?? "checking"} />
        <Status label="SQLite" value={health.data?.database ?? "checking"} />
        <Status label="Ollama" value={health.data?.ollama ?? "checking"} />
        <Status label="Model" value={health.data?.model ?? "-"} />
      </section>
      <section className="panel">
        <h2>언어</h2>
        <div className="button-row">
          <button onClick={() => changeLanguage("ko")}>한국어</button>
          <button className="secondary" onClick={() => changeLanguage("en")}>English</button>
        </div>
      </section>
    </main>
  );
}

function Status({ label, value }: { label: string; value: string }) {
  return <div className="status-card"><span>{label}</span><strong>{value}</strong></div>;
}

