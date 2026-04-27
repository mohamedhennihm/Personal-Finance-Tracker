from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.schemas.user import UserCreate, UserResponse, Token
from app.services import auth_service

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user_create: UserCreate, db: AsyncSession = Depends(get_db)):
    """Register a new user."""
    return await auth_service.register_user(db, user_create)

@router.post("/login", response_model=Token)
async def login(user_login: UserCreate, db: AsyncSession = Depends(get_db)):
    """Login and return a JWT token."""
    return await auth_service.authenticate_user(db, user_login)
