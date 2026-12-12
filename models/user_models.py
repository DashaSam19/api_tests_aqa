from pydantic import BaseModel


class User(BaseModel):
    email: str
    name: str


class RegisterResponse(BaseModel):
    success: bool
    user: User
    accessToken: str
    refreshToken: str


class ErrorResponse(BaseModel):
    success: bool
    message: str


class LoginResponse(BaseModel):
    success: bool
    accessToken: str
    refreshToken: str
    user: User
