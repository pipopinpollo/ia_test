from pydantic import BaseModel

from app.schemas.team import TeamRead


class MatchResult(BaseModel):
    stage: str
    home: TeamRead
    away: TeamRead
    home_goals: int
    away_goals: int
    winner: TeamRead
    decided_by_penalties: bool = False


class GroupStanding(BaseModel):
    team: TeamRead
    played: int
    won: int
    drawn: int
    lost: int
    goals_for: int
    goals_against: int
    goal_difference: int
    points: int


class GroupResult(BaseModel):
    group: str
    matches: list[MatchResult]
    standings: list[GroupStanding]
    qualified: list[TeamRead]


class TournamentResult(BaseModel):
    groups: list[GroupResult]
    round_of_16: list[MatchResult]
    quarter_finals: list[MatchResult]
    semi_finals: list[MatchResult]
    final: MatchResult
    champion: TeamRead
