from uuid import UUID
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.schemas.category import CategoryCreate, CategoryUpdate, CategoryResponse
from app.services import category_service

router = APIRouter(prefix="/categories", tags=["categories"])

@router.post("/", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
async def create_category(category: CategoryCreate, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await category_service.create_category(db, category, current_user.id)

@router.get("/", response_model=list[CategoryResponse])
async def read_categories(db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await category_service.get_categories(db, current_user.id)

@router.get("/{category_id}", response_model=CategoryResponse)
async def read_category(category_id: UUID, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await category_service.get_category(db, category_id, current_user.id)

@router.put("/{category_id}", response_model=CategoryResponse)
async def update_category(category_id: UUID, update_data: CategoryUpdate, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await category_service.update_category(db, category_id, update_data, current_user.id)

@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_category(category_id: UUID, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    await category_service.delete_category(db, category_id, current_user.id)
