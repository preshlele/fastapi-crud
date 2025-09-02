import re
from uuid import UUID
from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class UserBase(BaseModel):
    """Base user schema with minimal validation - complex validation handled by UserValidator"""
    firstname: str
    lastname: Optional[str]
    email: EmailStr
    phone_number: str
    dob: str
    emergency_contact: str
    emergency_name: str
    is_active: bool = True


class UserCreate(UserBase):
    """Schema for creating a new user"""
    pass


class UserUpdate(BaseModel):
    """Schema for updating a user"""
    firstname: Optional[str] = None
    lastname: Optional[str] = None
    email: Optional[EmailStr] = None
    phone_number: Optional[str] = None
    dob: Optional[str] = None
    emergency_contact: Optional[str] = None
    emergency_name: Optional[str] = None
    is_active: Optional[bool] = None


class User(UserBase):
    """Response schema for user data"""
    id: UUID
    created_at: datetime
    updated_at: Optional[datetime] = None
    
