import { RouterProvider } from "react-router-dom";
import { useHealth } from "@/features/health";
import { router } from "./router";

function AppHeader() {
  const health = useHealth();
  return (
    <header className="app-header">
      <a className="brand" href="/setup">묘연 <span>猫緣</span></a>
      <nav>
        <a href="/setup">설정</a><a href="/village">마을</a>
        <a href="/relations">관계</a><a href="/report">리포트</a>
      </nav>
      <span className={`health-dot ${health.data?.ollama ?? "checking"}`}>Ollama {health.data?.ollama ?? "checking"}</span>
    </header>
  );
}

export function App() {
  return (
    <>
      <AppHeader />
      <RouterProvider router={router} />
    </>
  );
}
