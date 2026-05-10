from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session, select
from database import get_session
from models import User, UserCreate, RechargeRequest

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", response_model=User)
def create_user(user_data: UserCreate, session: Session = Depends(get_session)):
    new_user = User(name=user_data.name, balance=user_data.initial_balance)
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    return new_user

@router.get("/{user_id}", response_model=User)
def get_user(user_id: int, session: Session = Depends(get_session)):
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.post("/{user_id}/recharge", response_model=User)
def recharge_balance(user_id: int, req: RechargeRequest, session: Session = Depends(get_session)):
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    user.balance += req.amount
    session.add(user)
    session.commit()
    session.refresh(user)
    return user