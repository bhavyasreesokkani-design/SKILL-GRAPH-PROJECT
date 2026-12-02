from fastapi import APIRouter, Depends, status
from app.schemas.user import UserRegister, UserLogin, TokenResponse, UserResponse
from app.services.auth_service import register_user, authenticate_user
from app.core.deps import get_current_user

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def register(payload: UserRegister):
    result = await register_user(payload.name, payload.email, payload.password)
    return result

@router.post("/login", response_model=TokenResponse)
async def login(payload: UserLogin):
    result = await authenticate_user(payload.email, payload.password)
    return result

@router.get("/me", response_model=UserResponse)
async def get_me(current_user: dict = Depends(get_current_user)):
    return current_user
