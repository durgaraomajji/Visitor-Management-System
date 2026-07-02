from pydantic import BaseModel, ConfigDict
from datetime import date, time
from typing import Optional, Literal


class VisitBase(BaseModel):
    visitor_id: int

    host_name: str

    department: str

    visit_date: date

    check_in: Optional[time] = None

    check_out: Optional[time] = None

    status: Literal[
        "Scheduled",
        "Checked In",
        "Checked Out",
        "Cancelled"
    ] = "Scheduled"


class VisitCreate(VisitBase):
    pass


class VisitUpdate(BaseModel):
    host_name: Optional[str] = None

    department: Optional[str] = None

    visit_date: Optional[date] = None

    check_in: Optional[time] = None

    check_out: Optional[time] = None

    status: Optional[
        Literal[
            "Scheduled",
            "Checked In",
            "Checked Out",
            "Cancelled"
        ]
    ] = None


class VisitResponse(VisitBase):
    id: int

    model_config = ConfigDict(
        from_attributes=True
    )