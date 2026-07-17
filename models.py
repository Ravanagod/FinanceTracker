from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import date


# ==========================================
# USER MODELS
# ==========================================

class UserRegister(BaseModel):
    username: str = Field(..., min_length=3, max_length=30)
    email: EmailStr
    password: str = Field(..., min_length=6)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: str
    username: str
    email: EmailStr


# ==========================================
# JWT TOKEN MODEL
# ==========================================

class Token(BaseModel):
    access_token: str
    token_type: str


# ==========================================
# TRANSACTION MODELS
# ==========================================

class TransactionCreate(BaseModel):
    type: str
    category: str
    amount: float = Field(..., gt=0)
    description: Optional[str] = ""
    date: date


class TransactionUpdate(BaseModel):
    type: str
    category: str
    amount: float = Field(..., gt=0)
    description: Optional[str] = ""
    date: date


class TransactionResponse(BaseModel):
    id: str
    user_id: str
    type: str
    category: str
    amount: float
    description: str
    date: date


# ==========================================
# BUDGET MODELS
# ==========================================

class BudgetCreate(BaseModel):
    month: str
    budget: float = Field(..., gt=0)


class BudgetUpdate(BaseModel):
    budget: float = Field(..., gt=0)


class BudgetResponse(BaseModel):
    id: str
    user_id: str
    month: str
    budget: float


# ==========================================
# ANALYTICS MODELS
# ==========================================

class DashboardResponse(BaseModel):
    total_income: float
    total_expense: float
    balance: float
    savings: float


class CategoryAnalytics(BaseModel):
    category: str
    amount: float


class MonthlyAnalytics(BaseModel):
    month: str
    income: float
    expense: float