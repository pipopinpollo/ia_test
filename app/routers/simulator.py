from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.simulator import TournamentResult
from app.services.simulator_service import SimulatorService


router = APIRouter(prefix="/simulator", tags=["simulator"])


@router.post("/run", response_model=TournamentResult)
def run_simulator(db: Session = Depends(get_db)):
    return SimulatorService(db).run()
