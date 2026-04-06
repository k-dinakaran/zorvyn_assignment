from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserBase(BaseModel):
    name: str
    email: EmailStr
    role: str

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    role: Optional[str] = None

class UserStatusUpdate(BaseModel):
    status: str

class UserResponse(UserBase):
    id: int
    status: str
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True

from typing import List

class PaginatedUserResponse(BaseModel):
    page: int
    limit: int
    total: int
    data: List[UserResponse]
