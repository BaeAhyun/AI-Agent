import { Navigate, createBrowserRouter } from "react-router-dom";
import { AgentDetailPage } from "@/pages/AgentDetailPage";
import { RelationsPage } from "@/pages/RelationsPage";
import { ReportPage } from "@/pages/ReportPage";
import { SetupPage } from "@/pages/SetupPage";
import { VillagePage } from "@/pages/VillagePage";

export const router = createBrowserRouter([
  { path: "/", element: <Navigate to="/setup" replace /> },
  { path: "/setup", element: <SetupPage /> },
  { path: "/village", element: <VillagePage /> },
  { path: "/agents/:agentId", element: <AgentDetailPage /> },
  { path: "/relations", element: <RelationsPage /> },
  { path: "/report", element: <ReportPage /> },
  { path: "*", element: <main className="page"><h1>404</h1><p>페이지를 찾을 수 없습니다.</p></main> }
]);

