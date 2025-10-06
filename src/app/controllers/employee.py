from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from typing import Optional
from datetime import datetime

from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate, EmployeeUpdate

class EmployeeController:
    """Controller for employee business logic"""

    @staticmethod
    def create_employee(db: Session, employee: EmployeeCreate) -> Employee:
        """Create a new employee"""
        # Check if email already exists
        existing = db.query(Employee).filter(Employee.email == employee.email).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        # Create new employee
        db_employee = Employee(**employee.model_dump())
        db.add(db_employee)
        db.commit()
        db.refresh(db_employee)
        return db_employee

    @staticmethod
    def get_all_employees(
        db: Session,
        skip: int = 0,
        limit: int = 100,
        department: Optional[str] = None
    ) -> tuple[list[Employee], int]:
        """Get all employees with optional filtering and pagination"""
        query = db.query(Employee)
        
        # Apply department filter if provided
        if department:
            query = query.filter(Employee.department == department)
        
        # Get total count
        total = query.count()
        
        # Apply pagination
        employees = query.offset(skip).limit(limit).all()
        
        return employees, total


    @staticmethod
    def get_employee_by_id(db: Session, employee_id: int) -> Employee:
        """Get employee by ID"""
        employee = db.query(Employee).filter(Employee.id == employee_id).first()
        if not employee:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Employee with id {employee_id} not found"
            )
        return employee


    @staticmethod
    def update_employee(
        db: Session,
        employee_id: int,
        employee_update: EmployeeUpdate
    ) -> Employee:
        """Update an existing employee"""
        db_employee = EmployeeController.get_employee_by_id(db, employee_id)
        
        # Check email uniqueness if email is being updated
        if employee_update.email and employee_update.email != db_employee.email:
            existing = db.query(Employee).filter(
                Employee.email == employee_update.email
            ).first()
            if existing:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email already registered"
                )
        
        # Update only provided fields
        update_data = employee_update.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_employee, key, value)
        
        db_employee.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(db_employee)
        return db_employee
    

    @staticmethod
    def delete_employee(db: Session, employee_id: int) -> None:
        """Delete an employee"""
        db_employee = EmployeeController.get_employee_by_id(db, employee_id)
        db.delete(db_employee)
        db.commit()

    @staticmethod
    def get_employee_count(db: Session) -> int:
        """Get total count of employees"""
        return db.query(Employee).count()