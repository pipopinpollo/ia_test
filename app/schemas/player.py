from pydantic import BaseModel, Field


class PlayerBase(BaseModel):
    first_name: str = Field(min_length=2, max_length=60)
    last_name: str = Field(min_length=2, max_length=60)
    position: str = Field(min_length=2, max_length=30)
    number: int = Field(ge=1, le=99)
    team_id: int


class PlayerCreate(PlayerBase):
    pass


class PlayerUpdate(BaseModel):
    first_name: str | None = Field(default=None, min_length=2, max_length=60)
    last_name: str | None = Field(default=None, min_length=2, max_length=60)
    position: str | None = Field(default=None, min_length=2, max_length=30)
    number: int | None = Field(default=None, ge=1, le=99)
    team_id: int | None = None


class PlayerRead(PlayerBase):
    id: int

    model_config = {"from_attributes": True}
