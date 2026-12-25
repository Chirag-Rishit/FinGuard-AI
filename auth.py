
from pydantic import BaseModel, EmailStr, Field


class LoginRequest(BaseModel):

    email: EmailStr
    password: str = Field(min_length=1)


class UserResponse(BaseModel):

    id: int
    email: EmailStr
    full_name: str
    role: str
    is_active: bool


class TokenResponse(BaseModel):

    access_token: str
    token_type: str = "bearer"
    user: UserResponse
