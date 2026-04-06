from pydantic import BaseModel
from typing import List, Optional
from datetime import date

class DashboardSummary(BaseModel):
    total_income: float
    total_expense: float
    net_balance: float

class CategoryWiseResponse(BaseModel):
    category: str
    total: float

class RecentActivityResponse(BaseModel):
    amount: float
    category: str
    date: date

class MonthlyTrendResponse(BaseModel):
    month: str
    income: float
    expense: float
