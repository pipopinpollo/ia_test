from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.player import PlayerCreate, PlayerRead, PlayerUpdate
from app.services.player_service import PlayerService


router = APIRouter(prefix="/players", tags=["players"])


@router.get("", response_model=list[PlayerRead])
def list_players(team_id: int | None = None, db: Session = Depends(get_db)):
    return PlayerService(db).list(team_id=team_id)


@router.post("", response_model=PlayerRead, status_code=status.HTTP_201_CREATED)
def create_player(data: PlayerCreate, db: Session = Depends(get_db)):
    return PlayerService(db).create(data)


@router.get("/{player_id}", response_model=PlayerRead)
def get_player(player_id: int, db: Session = Depends(get_db)):
    return PlayerService(db).get(player_id)


@router.put("/{player_id}", response_model=PlayerRead)
def update_player(player_id: int, data: PlayerUpdate, db: Session = Depends(get_db)):
    return PlayerService(db).update(player_id, data)


@router.delete("/{player_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_player(player_id: int, db: Session = Depends(get_db)):
    PlayerService(db).delete(player_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
