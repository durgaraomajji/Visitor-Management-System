from pydantic import BaseModel, EmailStr
from typing import Literal


class UserRegister(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: Literal["Admin", "Receptionist"]


class UserLogin(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    user_id: int | None = None


class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: str

    class Config:
        from_attributes = True