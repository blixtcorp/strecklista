from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session
from database import get_session
from models import User, Item, PurchaseRequest

router = APIRouter(prefix="/purchase", tags=["Transactions"])

@router.post("/")
def purchase_item(req: PurchaseRequest, session: Session = Depends(get_session)):
    user = session.get(User, req.user_id)
    item = session.get(Item, req.item_id)
    
    if not user or not item:
        raise HTTPException(status_code=404, detail="User or Item not found")
    
    if item.stock <= 0:
        raise HTTPException(status_code=400, detail="Out of stock")
    
    if user.balance < item.price:
        raise HTTPException(status_code=400, detail="Insufficient funds")

    user.balance -= item.price
    item.stock -= 1
    
    session.add(user)
    session.add(item)
    session.commit()
    
    return {"message": "välkommen åter!", "new_balance": round(user.balance, 2)}