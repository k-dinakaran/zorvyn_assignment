from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, desc, case
from typing import List, Optional, Union
from datetime import date

from app.database import get_db
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.models.record import FinancialRecord
from app.schemas.dashboard import (
    DashboardSummary,
    CategoryWiseResponse,
    RecentActivityResponse,
    MonthlyTrendResponse
)

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)

def get_base_query(
    db: Session,
    current_user: User,
    user_id: Optional[int] = None,
    role: Optional[str] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None
):
    query = db.query(FinancialRecord)
    
    if current_user.role == "admin":
        if role:
            query = query.join(User, FinancialRecord.user_id == User.id).filter(User.role == role)
        if user_id:
            query = query.filter(FinancialRecord.user_id == user_id)
    else:
        query = query.filter(FinancialRecord.user_id == current_user.id)

    if start_date:
        query = query.filter(FinancialRecord.date >= start_date)
    if end_date:
        query = query.filter(FinancialRecord.date <= end_date)
        
    return query

@router.get("/summary")
async def get_dashboard_summary(
    user_id: Optional[int] = Query(None),
    role: Optional[str] = Query(None),
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = get_base_query(db, current_user, user_id, role, start_date, end_date)
    
    if not query.first():
        return {}
    
    income_query = query.filter(FinancialRecord.type == "income").with_entities(func.coalesce(func.sum(FinancialRecord.amount), 0))
    expense_query = query.filter(FinancialRecord.type == "expense").with_entities(func.coalesce(func.sum(FinancialRecord.amount), 0))
    
    total_income = income_query.scalar() or 0.0
    total_expense = expense_query.scalar() or 0.0
    
    return DashboardSummary(
        total_income=total_income,
        total_expense=total_expense,
        net_balance=total_income - total_expense
    )

@router.get("/category-wise")
async def get_category_wise_data(
    user_id: Optional[int] = Query(None),
    role: Optional[str] = Query(None),
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = get_base_query(db, current_user, user_id, role, start_date, end_date)
    
    results = query.with_entities(
        FinancialRecord.category,
        func.sum(FinancialRecord.amount).label("total")
    ).group_by(FinancialRecord.category).all()
    
    if not results:
        return []
        
    return [CategoryWiseResponse(category=r.category, total=r.total) for r in results if r.category is not None]

@router.get("/recent")
async def get_recent_activities(
    user_id: Optional[int] = Query(None),
    role: Optional[str] = Query(None),
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = get_base_query(db, current_user, user_id, role, start_date, end_date)
    
    results = query.order_by(desc(FinancialRecord.date), desc(FinancialRecord.created_at)).limit(5).all()
    
    if not results:
        return []
        
    return [RecentActivityResponse(
        amount=r.amount,
        category=r.category or "Uncategorized",
        date=r.date
    ) for r in results]

@router.get("/monthly")
async def get_monthly_trends(
    user_id: Optional[int] = Query(None),
    role: Optional[str] = Query(None),
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = get_base_query(db, current_user, user_id, role, start_date, end_date)
    
    month_expr = func.to_char(FinancialRecord.date, 'YYYY-MM').label("month")
    
    results = query.with_entities(
        month_expr,
        func.sum(case((FinancialRecord.type == 'income', FinancialRecord.amount), else_=0)).label("income"),
        func.sum(case((FinancialRecord.type == 'expense', FinancialRecord.amount), else_=0)).label("expense")
    ).group_by(month_expr).order_by(month_expr).all()
    
    if not results:
        return []

    return [MonthlyTrendResponse(
        month=r.month,
        income=r.income,
        expense=r.expense
    ) for r in results if r.month is not None]
