from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.player_repository import PlayerRepository
from app.repositories.team_repository import TeamRepository
from app.schemas.player import PlayerCreate, PlayerUpdate


class PlayerService:
    def __init__(self, db: Session):
        self.repository = PlayerRepository(db)
        self.team_repository = TeamRepository(db)

    def list(self, team_id: int | None = None):
        return self.repository.list(team_id=team_id)

    def get(self, player_id: int):
        player = self.repository.get(player_id)
        if player is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Jugador no encontrado")
        return player

    def create(self, data: PlayerCreate):
        self._ensure_team(data.team_id)
        return self.repository.create(data)

    def update(self, player_id: int, data: PlayerUpdate):
        player = self.get(player_id)
        if data.team_id is not None:
            self._ensure_team(data.team_id)
        return self.repository.update(player, data)

    def delete(self, player_id: int) -> None:
        self.repository.delete(self.get(player_id))

    def _ensure_team(self, team_id: int) -> None:
        if self.team_repository.get(team_id) is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Equipo no encontrado")
