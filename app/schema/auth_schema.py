from pydantic import BaseModel,EmailStr,Field
from typing import Literal
from datetime import datetime

class RegisterRequest(BaseModel): 
    name: str=Field(...,min_length=3, max_length=100)
    email:EmailStr
    mobile_number: str= Field(..., pattern=r"^[6-9]\d{9}$")
    password: str=Field(...,min_length=8,max_length=20)
    designation: str=Field(..., min_length=2, max_length=100)
    role: Literal["admin","recruiter"]
    recruiter_type: Literal[
        "Development Recruiter",
        "QA Recruiter",
        "Data/AI Recruiter",
        "HR Recruiter",
        "Sales Recruiter",
        "Marketing Recruiter",
        "Support Recruiter",
        "Finance Recruiter",
        "Product Recruiter",
        "Internship Recruiter"
    ]

class MessageResponse(BaseModel):
    message: str

class UserResponse(BaseModel):
    id: str
    name: str
    email: EmailStr
    mobile_number: str
    company: str
    designation: str
    role: str
    status: str
    created_at: datetime

class LoginRequest(BaseModel):
    email:EmailStr
    password:str=Field(...,min_length=8)

class LoginResponse(BaseModel):
    message: str
    access_token: str
    refresh_token: str
    token_type: str = "Bearer"
    user: UserResponse

class TokenResponse(BaseModel):
    access_token:str
    refresh_token:str
    token_type:str="Bearer"

class ChangePasswordRequest(BaseModel):
    old_password:str
    new_password:str=Field(...,min_length=8,max_length=20)

class ForgotPasswordRequest(BaseModel):
    email:EmailStr

class ResetPasswordRequest(BaseModel):
    token:str
    new_password:str=Field(...,min_length=8,max_length=20)
