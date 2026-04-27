from pydantic import BaseModel
from typing import Optional
from decimal import Decimal
from uuid import UUID
from datetime import date
from app.models.transaction import TransactionType

class TransactionBase(BaseModel):
    amount: Decimal
    type: TransactionType
    description: Optional[str] = None
    date: date
    category_id: Optional[UUID] = None

class TransactionCreate(TransactionBase):
    pass

class TransactionUpdate(BaseModel):
    amount: Optional[Decimal] = None
    type: Optional[TransactionType] = None
    description: Optional[str] = None
    date: Optional[date] = None
    category_id: Optional[UUID] = None

class TransactionResponse(TransactionBase):
    id: UUID
    user_id: UUID

    model_config = {"from_attributes": True}
