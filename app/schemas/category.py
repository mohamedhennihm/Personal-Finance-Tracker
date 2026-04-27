from pydantic import BaseModel
from typing import Optional
from decimal import Decimal
from uuid import UUID

class CategoryBase(BaseModel):
    name: str
    budget_limit: Optional[Decimal] = None

class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(CategoryBase):
    name: Optional[str] = None

class CategoryResponse(CategoryBase):
    id: UUID
    user_id: UUID

    model_config = {"from_attributes": True}
