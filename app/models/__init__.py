from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

from .user import User
from .category import Category
from .transaction import Transaction, TransactionType
