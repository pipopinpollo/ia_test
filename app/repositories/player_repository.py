from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.player import Player
from app.schemas.player import PlayerCreate, PlayerUpdate


class PlayerRepository:
    def __init__(self, db: Session):
        self.db = db

    def list(self, team_id: int | None = None) -> list[Player]:
        stmt = select(Player).order_by(Player.team_id, Player.number)
        if team_id is not None:
            stmt = stmt.where(Player.team_id == team_id)
        return list(self.db.scalars(stmt).all())

    def get(self, player_id: int) -> Player | None:
        return self.db.get(Player, player_id)

    def create(self, data: PlayerCreate) -> Player:
        player = Player(**data.model_dump())
        self.db.add(player)
        self.db.commit()
        self.db.refresh(player)
        return player

    def update(self, player: Player, data: PlayerUpdate) -> Player:
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(player, key, value)
        self.db.commit()
        self.db.refresh(player)
        return player

    def delete(self, player: Player) -> None:
        self.db.delete(player)
        self.db.commit()
