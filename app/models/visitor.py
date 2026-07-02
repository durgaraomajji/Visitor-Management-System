from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.database import Base


class Visitor(Base):
    __tablename__ = "visitors"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(
        String(100),
        nullable=False
    )

    phone = Column(
        String(10),
        unique=True,
        nullable=False
    )

    email = Column(
        String(100),
        unique=True,
        nullable=False
    )

    company = Column(
        String(100),
        nullable=False
    )

    purpose_of_visit = Column(
        String(255),
        nullable=False
    )

    visits = relationship(
        "Visit",
        back_populates="visitor",
        cascade="all, delete"
    )