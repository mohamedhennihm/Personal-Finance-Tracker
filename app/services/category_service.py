from uuid import UUID
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.category import Category
from app.schemas.category import CategoryCreate, CategoryUpdate

async def create_category(db: AsyncSession, category: CategoryCreate, user_id: UUID) -> Category:
    db_category = Category(**category.model_dump(), user_id=user_id)
    db.add(db_category)
    await db.commit()
    await db.refresh(db_category)
    return db_category

async def get_categories(db: AsyncSession, user_id: UUID) -> list[Category]:
    query = select(Category).where(Category.user_id == user_id)
    result = await db.execute(query)
    return result.scalars().all()

async def get_category(db: AsyncSession, category_id: UUID, user_id: UUID) -> Category:
    query = select(Category).where(Category.id == category_id, Category.user_id == user_id)
    result = await db.execute(query)
    category = result.scalars().first()
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
    return category

async def update_category(db: AsyncSession, category_id: UUID, update_data: CategoryUpdate, user_id: UUID) -> Category:
    db_category = await get_category(db, category_id, user_id)
    for key, value in update_data.model_dump(exclude_unset=True).items():
        setattr(db_category, key, value)
    await db.commit()
    await db.refresh(db_category)
    return db_category

async def delete_category(db: AsyncSession, category_id: UUID, user_id: UUID):
    db_category = await get_category(db, category_id, user_id)
    await db.delete(db_category)
    await db.commit()
    return {"message": "Category deleted successfully"}
