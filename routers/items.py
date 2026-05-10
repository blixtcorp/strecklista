from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from typing import List
from database import get_session
from models import Item, ItemCreate

router = APIRouter(prefix="/items", tags=["Inventory"])

@router.get("/", response_model=List[Item])
def list_items(session: Session = Depends(get_session)):
    # Select all items from the database
    statement = select(Item)
    items = session.exec(statement).all()
    return items

@router.post("/", response_model=Item)
def create_item(item_data: ItemCreate, session: Session = Depends(get_session)):
    # Create the DB model from the input data
    new_item = Item(
        name=item_data.name,
        price=item_data.price,
        stock=item_data.stock
    )
    session.add(new_item)
    session.commit()
    session.refresh(new_item)
    return new_item