from pydantic import BaseModel
from typing import List
from decimal import Decimal

class CategorySummary(BaseModel):
    category_name: str
    total_spent: Decimal

class AnalyticsSummaryResponse(BaseModel):
    total_income: Decimal
    total_expenses: Decimal
    net_balance: Decimal
    breakdown_by_category: List[CategorySummary]

class BudgetStatus(BaseModel):
    category_name: str
    budget_limit: Decimal
    total_spent: Decimal
    exceeded_by: Decimal

class BudgetAlertsResponse(BaseModel):
    alerts: List[BudgetStatus]
