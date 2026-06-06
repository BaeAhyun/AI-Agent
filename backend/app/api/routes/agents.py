from fastapi import APIRouter, Depends, Request
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Memory, Plan, Relation
from app.persistence.database import get_session
from app.schemas.agent import AgentCreate, AgentRead, AgentUpdate
from app.services.agent_service import create_agent, get_agent, list_agents, update_agent

router = APIRouter(prefix="/agents", tags=["agents"])


def response(request: Request, data: object) -> dict:
    return {
        "success": True,
        "data": data,
        "error": None,
        "request_id": request.state.request_id,
    }


@router.get("")
def agents(request: Request, session: Session = Depends(get_session)) -> dict:
    return response(request, [AgentRead.model_validate(item) for item in list_agents(session)])


@router.post("", status_code=201)
def add_agent(
    payload: AgentCreate, request: Request, session: Session = Depends(get_session)
) -> dict:
    return response(request, AgentRead.model_validate(create_agent(session, payload)))


@router.get("/{agent_id}")
def agent_detail(
    agent_id: str, request: Request, session: Session = Depends(get_session)
) -> dict:
    agent = get_agent(session, agent_id)
    plans = list(session.scalars(select(Plan).where(Plan.agent_id == agent_id)))
    memories = list(session.scalars(select(Memory).where(Memory.knower_id == agent_id)))
    relations = list(
        session.scalars(select(Relation).where(Relation.observer_id == agent_id))
    )
    data = AgentRead.model_validate(agent).model_dump()
    data.update(
        {
            "plans": [
                {
                    "day": item.day,
                    "start_minute": item.start_minute,
                    "end_minute": item.end_minute,
                    "place_id": item.place_id,
                    "purpose": item.purpose,
                }
                for item in plans
            ],
            "memories": [
                {
                    "id": item.id,
                    "owner_id": item.owner_id,
                    "fact": item.fact,
                    "confidence": item.confidence,
                    "round_id": item.round_id,
                }
                for item in memories
            ],
            "relations": [
                {
                    "target_id": item.target_id,
                    "day": item.day,
                    "affinity": item.affinity,
                    "caution": item.caution,
                    "reflection": item.reflection,
                }
                for item in relations
            ],
        }
    )
    return response(request, data)


@router.patch("/{agent_id}")
def edit_agent(
    agent_id: str,
    payload: AgentUpdate,
    request: Request,
    session: Session = Depends(get_session),
) -> dict:
    return response(
        request, AgentRead.model_validate(update_agent(session, agent_id, payload))
    )

