from uuid import UUID
from datetime import date
from typing import Optional
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import or_
from app.models.transaction import Transaction, TransactionType
from app.schemas.transaction import TransactionCreate, TransactionUpdate

async def create_transaction(db: AsyncSession, transaction: TransactionCreate, user_id: UUID) -> Transaction:
    db_transaction = Transaction(**transaction.model_dump(), user_id=user_id)
    db.add(db_transaction)
    await db.commit()
    await db.refresh(db_transaction)
    return db_transaction

async def get_transactions(
    db: AsyncSession, 
    user_id: UUID,
    type: Optional[TransactionType] = None,
    category_id: Optional[UUID] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None
) -> list[Transaction]:
    query = select(Transaction).where(Transaction.user_id == user_id)
    
    if type:
        query = query.where(Transaction.type == type)
    if category_id:
        query = query.where(Transaction.category_id == category_id)
    if start_date:
        query = query.where(Transaction.date >= start_date)
    if end_date:
        query = query.where(Transaction.date <= end_date)
        
    result = await db.execute(query)
    return result.scalars().all()

async def get_transaction(db: AsyncSession, transaction_id: UUID, user_id: UUID) -> Transaction:
    query = select(Transaction).where(Transaction.id == transaction_id, Transaction.user_id == user_id)
    result = await db.execute(query)
    transaction = result.scalars().first()
    if not transaction:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Transaction not found")
    return transaction

async def update_transaction(db: AsyncSession, transaction_id: UUID, update_data: TransactionUpdate, user_id: UUID) -> Transaction:
    db_transaction = await get_transaction(db, transaction_id, user_id)
    for key, value in update_data.model_dump(exclude_unset=True).items():
        setattr(db_transaction, key, value)
    await db.commit()
    await db.refresh(db_transaction)
    return db_transaction

async def delete_transaction(db: AsyncSession, transaction_id: UUID, user_id: UUID):
    db_transaction = await get_transaction(db, transaction_id, user_id)
    await db.delete(db_transaction)
    await db.commit()
    return {"message": "Transaction deleted successfully"}
