from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.schemas.analytics import AnalyticsSummaryResponse, BudgetAlertsResponse
from app.services import analytics_service

router = APIRouter(prefix="/analytics", tags=["analytics"])

@router.get("/summary", response_model=AnalyticsSummaryResponse)
async def get_summary(month: str, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    """Accepts month as YYYY-MM"""
    return await analytics_service.get_monthly_summary(db, current_user.id, month)

@router.get("/budget-status", response_model=BudgetAlertsResponse)
async def get_budget_status(db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await analytics_service.check_budget_status(db, current_user.id)
