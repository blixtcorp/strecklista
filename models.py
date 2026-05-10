from typing import Optional
from fastapi_users_db_sqlmodel import SQLModelBaseUserDB
from sqlmodel import Field, SQLModel

# The Database Table
class User(SQLModelBaseUserDB, table=True):
    # id, hashed_password, is_active, etc. are inherited
    balance: float = 0.0

# The Schemas for API Requests
class UserRead(SQLModel):
    id: int
    username: str
    balance: float

class UserCreate(SQLModel):
    username: str
    password: str

class UserUpdate(SQLModel):
    password: Optional[str] = None
    balance: Optional[float] = None

class ItemCreate(SQLModel):
    name: str
    price: float
    stock: int

class Item(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    price: float
    stock: int

class PurchaseRequest(SQLModel):
    user_id: int
    item_id: int

class RechargeRequest(SQLModel):
    amount: float