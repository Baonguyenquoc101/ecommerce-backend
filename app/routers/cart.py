from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.schemas.cart import CartItemCreate, CartItemRead
from app.crud import cart as crud_cart
from app.routers.user import get_current_user

router = APIRouter(prefix="/cart", tags=["Cart"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=CartItemRead)
def add_item(item: CartItemCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return crud_cart.add_to_cart(db, current_user.id, item)

@router.get("/", response_model=list[CartItemRead])
def view_cart(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return crud_cart.get_cart(db, current_user.id)

@router.delete("/{item_id}")
def remove_item(item_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    item = crud_cart.remove_from_cart(db, item_id, current_user.id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"deleted": item_id}
