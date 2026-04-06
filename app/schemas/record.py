from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime

class RecordBase(BaseModel):
    amount: float
    type: str 
    category: Optional[str] = None
    date: date
    notes: Optional[str] = None

class RecordCreate(RecordBase):
    pass

class RecordUpdate(BaseModel):
    amount: Optional[float] = None
    type: Optional[str] = None
    category: Optional[str] = None
    date: Optional[date] = None
    notes: Optional[str] = None

class RecordResponse(RecordBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True

from typing import List

class PaginatedRecordResponse(BaseModel):
    page: int
    limit: int
    total: int
    data: List[RecordResponse]

