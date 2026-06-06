from typing import Generic, TypeVar

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.persistence.database import Base

ModelT = TypeVar("ModelT", bound=Base)


class Repository(Generic[ModelT]):
    def __init__(self, session: Session, model: type[ModelT]) -> None:
        self.session = session
        self.model = model

    def get(self, identity: object) -> ModelT | None:
        return self.session.get(self.model, identity)

    def list(self) -> list[ModelT]:
        return list(self.session.scalars(select(self.model)))

    def add(self, entity: ModelT) -> ModelT:
        self.session.add(entity)
        self.session.flush()
        return entity

