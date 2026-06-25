from pydantic import BaseModel, Field

from app.schemas.player import PlayerRead


class TeamBase(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    country_code: str = Field(min_length=2, max_length=3)
    group: str = Field(min_length=1, max_length=1)
    ranking: int = Field(default=99, ge=1, le=250)


class TeamCreate(TeamBase):
    pass


class TeamUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=80)
    country_code: str | None = Field(default=None, min_length=2, max_length=3)
    group: str | None = Field(default=None, min_length=1, max_length=1)
    ranking: int | None = Field(default=None, ge=1, le=250)


class TeamRead(TeamBase):
    id: int

    model_config = {"from_attributes": True}


class TeamWithPlayers(TeamRead):
    players: list[PlayerRead] = []
