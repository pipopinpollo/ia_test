from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.repositories.team_repository import TeamRepository
from app.schemas.team import TeamCreate, TeamUpdate


class TeamService:
    def __init__(self, db: Session):
        self.repository = TeamRepository(db)

    def list(self):
        return self.repository.list()

    def get(self, team_id: int):
        team = self.repository.get(team_id)
        if team is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Equipo no encontrado")
        return team

    def create(self, data: TeamCreate):
        try:
            return self.repository.create(data)
        except IntegrityError as exc:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Ya existe un equipo con ese nombre o codigo",
            ) from exc

    def update(self, team_id: int, data: TeamUpdate):
        team = self.get(team_id)
        try:
            return self.repository.update(team, data)
        except IntegrityError as exc:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Ya existe un equipo con ese nombre o codigo",
            ) from exc

    def delete(self, team_id: int) -> None:
        self.repository.delete(self.get(team_id))
