from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    Time,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database import Base


class Visit(Base):
    __tablename__ = "visits"

    id = Column(Integer, primary_key=True, index=True)

    visitor_id = Column(
        Integer,
        ForeignKey("visitors.id"),
        nullable=False
    )

    host_name = Column(
        String(100),
        nullable=False
    )

    department = Column(
        String(100),
        nullable=False
    )

    visit_date = Column(
        Date,
        nullable=False
    )

    check_in = Column(
        Time,
        nullable=True
    )

    check_out = Column(
        Time,
        nullable=True
    )

    status = Column(
        String(20),
        nullable=False,
        default="Scheduled"
    )

    visitor = relationship(
        "Visitor",
        back_populates="visits"
    )