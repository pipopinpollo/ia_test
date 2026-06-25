import random
from itertools import combinations
from string import ascii_uppercase

from sqlalchemy.orm import Session

from app.models.player import Player
from app.models.team import Team
from app.repositories.team_repository import TeamRepository


SEED_TEAMS = [
    ("Argentina", "ARG"),
    ("Brasil", "BRA"),
    ("Francia", "FRA"),
    ("Inglaterra", "ENG"),
    ("Espana", "ESP"),
    ("Alemania", "GER"),
    ("Portugal", "POR"),
    ("Paises Bajos", "NED"),
    ("Italia", "ITA"),
    ("Uruguay", "URU"),
    ("Belgica", "BEL"),
    ("Croacia", "CRO"),
    ("Mexico", "MEX"),
    ("Estados Unidos", "USA"),
    ("Canada", "CAN"),
    ("Japon", "JPN"),
    ("Corea del Sur", "KOR"),
    ("Marruecos", "MAR"),
    ("Senegal", "SEN"),
    ("Nigeria", "NGA"),
    ("Ghana", "GHA"),
    ("Suiza", "SUI"),
    ("Dinamarca", "DEN"),
    ("Suecia", "SWE"),
    ("Colombia", "COL"),
    ("Ecuador", "ECU"),
    ("Chile", "CHI"),
    ("Paraguay", "PAR"),
    ("Australia", "AUS"),
    ("Iran", "IRN"),
    ("Arabia Saudita", "KSA"),
    ("Qatar", "QAT"),
]

POSITIONS = ["Arquero", "Defensor", "Mediocampista", "Delantero"]


class SimulatorService:
    def __init__(self, db: Session):
        self.db = db
        self.team_repository = TeamRepository(db)

    def run(self) -> dict:
        teams = self._ensure_32_teams()
        grouped = self._group_teams(teams)
        group_results = [self._simulate_group(group, grouped[group]) for group in sorted(grouped)]
        qualified = [team for result in group_results for team in result["qualified"]]

        round_of_16_pairs = self._round_of_16_pairs(qualified)
        round_of_16 = self._simulate_knockout("Octavos", round_of_16_pairs)
        quarter_finals = self._simulate_knockout("Cuartos", self._pair_winners(round_of_16))
        semi_finals = self._simulate_knockout("Semifinales", self._pair_winners(quarter_finals))
        final = self._simulate_knockout("Final", self._pair_winners(semi_finals))[0]

        return {
            "groups": group_results,
            "round_of_16": round_of_16,
            "quarter_finals": quarter_finals,
            "semi_finals": semi_finals,
            "final": final,
            "champion": final["winner"],
        }

    def _ensure_32_teams(self) -> list[Team]:
        teams = self.team_repository.list()
        if len(teams) == 32:
            return teams

        for team in teams:
            self.team_repository.delete(team)

        created = []
        for index, (name, code) in enumerate(SEED_TEAMS):
            group = ascii_uppercase[index // 4]
            team = Team(name=name, country_code=code, group=group, ranking=index + 1)
            team.players = [
                Player(
                    first_name=f"Jugador{number}",
                    last_name=code,
                    position=POSITIONS[(number - 1) % len(POSITIONS)],
                    number=number,
                )
                for number in range(1, 24)
            ]
            created.append(team)
        return self.team_repository.bulk_create(created)

    def _group_teams(self, teams: list[Team]) -> dict[str, list[Team]]:
        grouped: dict[str, list[Team]] = {}
        for team in sorted(teams, key=lambda item: (item.group, item.ranking)):
            grouped.setdefault(team.group, []).append(team)
        return grouped

    def _simulate_group(self, group: str, teams: list[Team]) -> dict:
        table = {
            team.id: {
                "team": team,
                "played": 0,
                "won": 0,
                "drawn": 0,
                "lost": 0,
                "goals_for": 0,
                "goals_against": 0,
                "goal_difference": 0,
                "points": 0,
            }
            for team in teams
        }
        matches = []
        for home, away in combinations(teams, 2):
            home_goals = random.randint(0, 5)
            away_goals = random.randint(0, 5)
            winner = home if home_goals >= away_goals else away
            matches.append(self._match("Grupo " + group, home, away, home_goals, away_goals, winner))
            self._apply_group_result(table, home, away, home_goals, away_goals)

        standings = sorted(
            table.values(),
            key=lambda row: (
                row["points"],
                row["goal_difference"],
                row["goals_for"],
                -row["team"].ranking,
            ),
            reverse=True,
        )
        return {
            "group": group,
            "matches": matches,
            "standings": standings,
            "qualified": [standings[0]["team"], standings[1]["team"]],
        }

    def _apply_group_result(self, table: dict, home: Team, away: Team, home_goals: int, away_goals: int) -> None:
        for team, goals_for, goals_against in ((home, home_goals, away_goals), (away, away_goals, home_goals)):
            row = table[team.id]
            row["played"] += 1
            row["goals_for"] += goals_for
            row["goals_against"] += goals_against
            row["goal_difference"] = row["goals_for"] - row["goals_against"]

        if home_goals > away_goals:
            table[home.id]["won"] += 1
            table[away.id]["lost"] += 1
            table[home.id]["points"] += 3
        elif away_goals > home_goals:
            table[away.id]["won"] += 1
            table[home.id]["lost"] += 1
            table[away.id]["points"] += 3
        else:
            table[home.id]["drawn"] += 1
            table[away.id]["drawn"] += 1
            table[home.id]["points"] += 1
            table[away.id]["points"] += 1

    def _round_of_16_pairs(self, qualified: list[Team]) -> list[tuple[Team, Team]]:
        return [
            (qualified[0], qualified[3]),
            (qualified[2], qualified[1]),
            (qualified[4], qualified[7]),
            (qualified[6], qualified[5]),
            (qualified[8], qualified[11]),
            (qualified[10], qualified[9]),
            (qualified[12], qualified[15]),
            (qualified[14], qualified[13]),
        ]

    def _simulate_knockout(self, stage: str, pairs: list[tuple[Team, Team]]) -> list[dict]:
        return [self._simulate_elimination_match(stage, home, away) for home, away in pairs]

    def _simulate_elimination_match(self, stage: str, home: Team, away: Team) -> dict:
        home_goals = random.randint(0, 5)
        away_goals = random.randint(0, 5)
        decided_by_penalties = False
        if home_goals == away_goals:
            decided_by_penalties = True
            winner = random.choice([home, away])
        else:
            winner = home if home_goals > away_goals else away
        return self._match(stage, home, away, home_goals, away_goals, winner, decided_by_penalties)

    def _pair_winners(self, matches: list[dict]) -> list[tuple[Team, Team]]:
        winners = [match["winner"] for match in matches]
        return [(winners[index], winners[index + 1]) for index in range(0, len(winners), 2)]

    def _match(
        self,
        stage: str,
        home: Team,
        away: Team,
        home_goals: int,
        away_goals: int,
        winner: Team,
        decided_by_penalties: bool = False,
    ) -> dict:
        return {
            "stage": stage,
            "home": home,
            "away": away,
            "home_goals": home_goals,
            "away_goals": away_goals,
            "winner": winner,
            "decided_by_penalties": decided_by_penalties,
        }
