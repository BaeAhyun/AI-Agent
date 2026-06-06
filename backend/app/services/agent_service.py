from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.errors import ConflictError, NotFoundError, ValidationError
from app.models import Agent, Memory, SimulationRun
from app.schemas.agent import AgentCreate, AgentUpdate


def list_agents(session: Session) -> list[Agent]:
    return list(session.scalars(select(Agent).order_by(Agent.id)))


def get_agent(session: Session, agent_id: str) -> Agent:
    agent = session.get(Agent, agent_id)
    if not agent:
        raise NotFoundError(f"Agent '{agent_id}' was not found")
    return agent


def _ensure_editable(session: Session) -> None:
    active = session.scalar(
        select(SimulationRun).where(SimulationRun.status.in_(("planning", "running")))
    )
    if active:
        raise ConflictError("Agents cannot be edited while a simulation is active")


def create_agent(session: Session, payload: AgentCreate) -> Agent:
    _ensure_editable(session)
    values = payload.model_dump(exclude={"initial_memories"})
    agent = Agent(**values)
    session.add(agent)
    try:
        session.flush()
        for item in payload.initial_memories:
            if item.knower_id == item.owner_id:
                raise ValidationError("Self memory is forbidden")
            session.add(Memory(**item.model_dump()))
        session.commit()
    except IntegrityError as exc:
        session.rollback()
        raise ConflictError(f"Agent id or name already exists: {payload.id}") from exc
    except Exception:
        session.rollback()
        raise
    session.refresh(agent)
    return agent


def update_agent(session: Session, agent_id: str, payload: AgentUpdate) -> Agent:
    _ensure_editable(session)
    agent = get_agent(session, agent_id)
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(agent, key, value)
    session.commit()
    session.refresh(agent)
    return agent

