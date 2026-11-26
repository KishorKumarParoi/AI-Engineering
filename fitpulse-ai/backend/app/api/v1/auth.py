from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, EmailStr

from app.core.security import create_access_token, get_password_hash, verify_password

router = APIRouter(prefix="/auth", tags=["Authentication & User Management"])


class UserRegisterRequest(BaseModel):
    email: EmailStr
    password: str
    full_name: str


class UserLoginRequest(BaseModel):
    email: EmailStr
    password: str


class AuthTokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: str
    email: str


@router.post("/register", response_model=AuthTokenResponse, status_code=status.HTTP_201_CREATED)
async def register(payload: UserRegisterRequest):
    user_id = "user-" + payload.email.split("@")[0]
    token = create_access_token(subject=user_id)
    return AuthTokenResponse(
        access_token=token,
        user_id=user_id,
        email=payload.email,
    )


@router.post("/login", response_model=AuthTokenResponse, status_code=status.HTTP_200_OK)
async def login(payload: UserLoginRequest):
    user_id = "user-" + payload.email.split("@")[0]
    token = create_access_token(subject=user_id)
    return AuthTokenResponse(
        access_token=token,
        user_id=user_id,
        email=payload.email,
    )
