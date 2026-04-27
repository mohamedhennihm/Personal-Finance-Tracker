from uuid import UUID
from datetime import datetime, date
from decimal import Decimal
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.sql import func
from app.models.transaction import Transaction, TransactionType
from app.models.category import Category
from app.schemas.analytics import AnalyticsSummaryResponse, CategorySummary, BudgetAlertsResponse, BudgetStatus

async def get_monthly_summary(db: AsyncSession, user_id: UUID, month: str) -> AnalyticsSummaryResponse:
    # month parsed as YYYY-MM
    try:
        target_year, target_month = map(int, month.split('-'))
    except ValueError:
        raise ValueError("Invalid month format. Use YYYY-MM")

    query = select(Transaction).where(
        Transaction.user_id == user_id,
        func.extract('year', Transaction.date) == target_year,
        func.extract('month', Transaction.date) == target_month
    )
    result = await db.execute(query)
    transactions = result.scalars().all()

    total_income = sum((t.amount for t in transactions if t.type == TransactionType.INCOME), Decimal(0))
    total_expenses = sum((t.amount for t in transactions if t.type == TransactionType.EXPENSE), Decimal(0))
    net_balance = total_income - total_expenses

    category_query = select(Category).where(Category.user_id == user_id)
    categories_result = await db.execute(category_query)
    categories = {c.id: c.name for c in categories_result.scalars().all()}

    breakdown = {}
    for t in transactions:
        if t.type == TransactionType.EXPENSE and t.category_id:
            cat_name = categories.get(t.category_id, "Unknown")
            breakdown[cat_name] = breakdown.get(cat_name, Decimal(0)) + t.amount

    breakdown_list = [CategorySummary(category_name=k, total_spent=v) for k, v in breakdown.items()]

    return AnalyticsSummaryResponse(
        total_income=total_income,
        total_expenses=total_expenses,
        net_balance=net_balance,
        breakdown_by_category=breakdown_list
    )

async def check_budget_status(db: AsyncSession, user_id: UUID) -> BudgetAlertsResponse:
    # Assuming budget limit is checked against expenses for the CURRENT month
    current_year = datetime.now().year
    current_month = datetime.now().month

    category_query = select(Category).where(Category.user_id == user_id, Category.budget_limit.isnot(None))
    categories_result = await db.execute(category_query)
    categories = categories_result.scalars().all()

    alerts = []
    for category in categories:
        tx_query = select(Transaction).where(
            Transaction.user_id == user_id,
            Transaction.category_id == category.id,
            Transaction.type == TransactionType.EXPENSE,
            func.extract('year', Transaction.date) == current_year,
            func.extract('month', Transaction.date) == current_month
        )
        tx_result = await db.execute(tx_query)
        expenses_total = sum((t.amount for t in tx_result.scalars().all()), Decimal(0))

        if expenses_total > category.budget_limit:
            alerts.append(BudgetStatus(
                category_name=category.name,
                budget_limit=category.budget_limit,
                total_spent=expenses_total,
                exceeded_by=expenses_total - category.budget_limit
            ))

    return BudgetAlertsResponse(alerts=alerts)
