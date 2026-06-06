import json
import re

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.errors import NotFoundError
from app.models import Agent, Memory, Relation
from app.schemas.report import AgentReport, TargetReport


def build_report(session: Session, subject_agent_id: str, model: str) -> AgentReport:
    subject = session.get(Agent, subject_agent_id)
    if not subject:
        raise NotFoundError(f"Agent '{subject_agent_id}' was not found")
    targets: list[TargetReport] = []
    for target in session.scalars(select(Agent).where(Agent.id != subject_agent_id)):
        facts = list(
            session.scalars(
                select(Memory.fact)
                .where(
                    Memory.knower_id == subject_agent_id,
                    Memory.owner_id == target.id,
                )
                .order_by(Memory.created_at)
            )
        )
        relation = session.scalar(
            select(Relation)
            .where(
                Relation.observer_id == subject_agent_id,
                Relation.target_id == target.id,
            )
            .order_by(Relation.day.desc())
        )
        targets.append(
            TargetReport(
                target_id=target.id,
                facts=facts,
                affinity=relation.affinity if relation else 50,
                caution=relation.caution if relation else 50,
                reflection=relation.reflection if relation else "",
            )
        )
    return AgentReport(
        subject_agent_id=subject_agent_id,
        model=model,
        period="Day 1-2",
        targets=targets,
    )


def render_markdown(report: AgentReport) -> str:
    lines = [
        f"# 묘연 관찰 리포트: {report.subject_agent_id}",
        "",
        f"- 모델: {report.model}",
        f"- 기간: {report.period}",
    ]
    for target in report.targets:
        lines.extend(["", f"## {target.target_id}", "", "### Facts"])
        lines.extend([f"- {fact}" for fact in target.facts] or ["- 기록 없음"])
        lines.extend(
            [
                "",
                "### Relation",
                f"- 친밀도: {target.affinity}",
                f"- 경계도: {target.caution}",
                f"- 회고: {target.reflection or '기록 없음'}",
            ]
        )
    return "\n".join(lines)


def safe_report_filename(agent_id: str, extension: str) -> str:
    safe_id = re.sub(r"[^a-zA-Z0-9_-]", "_", agent_id)
    return f"myoyeon-report-{safe_id}.{extension}"


def render_json(report: AgentReport) -> str:
    return json.dumps(report.model_dump(), ensure_ascii=False, indent=2)

