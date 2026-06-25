from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models.team import Team
from app.schemas.team import TeamCreate, TeamUpdate


class TeamRepository:
    def __init__(self, db: Session):
        self.db = db

    def list(self) -> list[Team]:
        stmt = select(Team).options(selectinload(Team.players)).order_by(Team.group, Team.ranking)
        return list(self.db.scalars(stmt).all())

    def get(self, team_id: int) -> Team | None:
        stmt = select(Team).options(selectinload(Team.players)).where(Team.id == team_id)
        return self.db.scalar(stmt)

    def count(self) -> int:
        return len(self.db.scalars(select(Team.id)).all())

    def create(self, data: TeamCreate) -> Team:
        team = Team(**data.model_dump())
        self.db.add(team)
        self.db.commit()
        self.db.refresh(team)
        return team

    def bulk_create(self, teams: list[Team]) -> list[Team]:
        self.db.add_all(teams)
        self.db.commit()
        for team in teams:
            self.db.refresh(team)
        return teams

    def update(self, team: Team, data: TeamUpdate) -> Team:
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(team, key, value)
        self.db.commit()
        self.db.refresh(team)
        return team

    def delete(self, team: Team) -> None:
        self.db.delete(team)
        self.db.commit()
