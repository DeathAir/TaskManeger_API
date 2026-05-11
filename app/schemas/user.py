import datetime

from pydantic import BaseModel, Field


class UserBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    email: str


class UserCreate(UserBase):
    password: str =  Field(..., min_length=6)

class UserResponse(UserBase):
    id: int
    created_at: datetime

class UserLogin(BaseModel):
    email: str
    password: str

class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "Bearer"