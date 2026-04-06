from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date

from app.database import get_db
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.models.record import FinancialRecord
from app.schemas.record import RecordCreate, RecordUpdate, RecordResponse, PaginatedRecordResponse

router = APIRouter(
    prefix="/records",
    tags=["Records"]
)

@router.post("", response_model=RecordResponse)
async def create_record(
    record: RecordCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role == "viewer":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Viewers cannot create records")
        
    if record.amount <= 0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="amount must be > 0")
    if record.type not in ("income", "expense"):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="type must be income or expense")
        
    new_record = FinancialRecord(
        amount=record.amount,
        type=record.type,
        category=record.category,
        date=record.date,
        notes=record.notes,
        user_id=current_user.id
    )
    db.add(new_record)
    db.commit()
    db.refresh(new_record)
    return new_record

@router.get("", response_model=PaginatedRecordResponse)
async def get_records(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    type: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(FinancialRecord)
    
    if current_user.role in ("viewer", "analyst"):
        query = query.filter(FinancialRecord.user_id == current_user.id)
        
    if type:
        query = query.filter(FinancialRecord.type == type)
    if category:
        query = query.filter(FinancialRecord.category == category)
    if start_date:
        query = query.filter(FinancialRecord.date >= start_date)
    if end_date:
        query = query.filter(FinancialRecord.date <= end_date)
        
    total = query.count()
    offset = (page - 1) * limit
    results = query.offset(offset).limit(limit).all()
    
    return {
        "page": page,
        "limit": limit,
        "total": total,
        "data": results
    }

@router.get("/{id}", response_model=RecordResponse)
async def get_record_by_id(
    id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    record = db.query(FinancialRecord).filter(FinancialRecord.id == id).first()
    if not record:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Record not found")
        
    if current_user.role in ("viewer", "analyst") and record.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Record not found")
        
    return record

@router.put("/{id}", response_model=RecordResponse)
async def update_record(
    id: int,
    record_update: RecordUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role == "viewer":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Viewers cannot update records")
        
    if record_update.amount is not None and record_update.amount <= 0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="amount must be > 0")
    if record_update.type is not None and record_update.type not in ("income", "expense"):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="type must be income or expense")

    record = db.query(FinancialRecord).filter(FinancialRecord.id == id).first()
    if not record:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Record not found")
        
    if current_user.role == "analyst" and record.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Record not found")

    update_data = record_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(record, key, value)
        
    db.commit()
    db.refresh(record)
    return record

@router.delete("/{id}")
async def delete_record(
    id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role in ("viewer", "analyst"):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to delete records")
        
    record = db.query(FinancialRecord).filter(FinancialRecord.id == id).first()
    if not record:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Record not found")
        
    db.delete(record)
    db.commit()
    return {"message": "Record deleted successfully"}
