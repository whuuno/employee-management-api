from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

class EmployeeBase(BaseModel):
    """Base employee schema with common fields"""
    first_name: str = Field(..., min_length=1, max_length=50, description="Employee's first name")
    last_name: str = Field(..., min_length=1, max_length=50, description="Employee's last name")
    email: EmailStr = Field(..., description="Employee's email address")
    department: str = Field(..., min_length=1, max_length=50, description="Department name")
    position: str = Field(..., min_length=1, max_length=50, description="Job position")
    salary: float = Field(..., gt=0, description="Employee's salary")

class EmployeeCreate(EmployeeBase):
    """Schema for creating a new employee"""
    pass

class EmployeeUpdate(BaseModel):
    """Schema for updating an employee (all fields optional)"""
    first_name: Optional[str] = Field(None, min_length=1, max_length=50)
    last_name: Optional[str] = Field(None, min_length=1, max_length=50)
    email: Optional[EmailStr] = None
    department: Optional[str] = Field(None, min_length=1, max_length=50)
    position: Optional[str] = Field(None, min_length=1, max_length=50)
    salary: Optional[float] = Field(None, gt=0)

class EmployeeResponse(EmployeeBase):
    """Schema for employee response with additional fields"""
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class EmployeeListResponse(BaseModel):
    """Schema for paginated employee list response"""
    total: int
    employees: list[EmployeeResponse]
    skip: int
    limit: int