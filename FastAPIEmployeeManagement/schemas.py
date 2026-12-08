from pydantic import BaseModel, Field, EmailStr


class EmployeeCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    department: str
    designation: str
    salary: float = Field(..., gt=0)


class EmployeeUpdate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    department: str
    designation: str
    salary: float = Field(..., gt=0)