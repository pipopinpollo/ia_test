from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Team(Base):
    __tablename__ = "teams"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(80), unique=True, index=True)
    country_code: Mapped[str] = mapped_column(String(3), unique=True, index=True)
    group: Mapped[str] = mapped_column(String(1), index=True)
    ranking: Mapped[int] = mapped_column(Integer, default=99)

    players = relationship(
        "Player",
        back_populates="team",
        cascade="all, delete-orphan",
        lazy="selectin",
    )
