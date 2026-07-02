from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional


class VisitorBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)

    phone: str = Field(
        ...,
        pattern=r"^[6-9]\d{9}$"
    )

    email: EmailStr

    company: str

    purpose_of_visit: str


class VisitorCreate(VisitorBase):
    pass


class VisitorUpdate(BaseModel):
    name: Optional[str] = None

    phone: Optional[str] = Field(
        default=None,
        pattern=r"^[6-9]\d{9}$"
    )

    email: Optional[EmailStr] = None

    company: Optional[str] = None

    purpose_of_visit: Optional[str] = None


class VisitorResponse(VisitorBase):
    id: int

    model_config = ConfigDict(
        from_attributes=True
    )