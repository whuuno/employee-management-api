from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import Optional

from app.database.connection import get_db
from app.schemas.employee import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse,
    EmployeeListResponse
)
from app.controllers.employee import EmployeeController

router = APIRouter(prefix="/employee", tags=["Employees"])

@router.post(
    "",
    response_model=EmployeeResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new employee",
    description="Create a new employee with the provided information"
)
async def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):
    """Create a new employee"""
    return EmployeeController.create_employee(db, employee)


@router.get(
    "",
    response_model=EmployeeListResponse,
    summary="Get all employees",
    description="Retrieve all employees with optional filtering and pagination"
)
async def get_all_employees(
    skip: int = 0,
    limit: int = 100,
    department: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get all employees with optional filtering"""
    employees, total = EmployeeController.get_all_employees(db, skip, limit, department)
    return {
        "total": total,
        "employees": employees,
        "skip": skip,
        "limit": limit
    }


@router.get(
    "/{employee_id}",
    response_model=EmployeeResponse,
    summary="Get employee by ID",
    description="Retrieve a specific employee by their ID"
)
async def get_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):
    """Get a specific employee by ID"""
    return EmployeeController.get_employee_by_id(db, employee_id)


@router.put(
    "/{employee_id}",
    response_model=EmployeeResponse,
    summary="Update an employee",
    description="Update an existing employee's information"
)
async def update_employee(
    employee_id: int,
    employee_update: EmployeeUpdate,
    db: Session = Depends(get_db)
):
    """Update an existing employee"""
    return EmployeeController.update_employee(db, employee_id, employee_update)


@router.delete(
    "/{employee_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete an employee",
    description="Delete an employee by their ID"
)
async def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):
    """Delete an employee"""
    EmployeeController.delete_employee(db, employee_id)
    return None
