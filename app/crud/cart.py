from sqlalchemy.orm import Session
from app.models.cart_item import CartItem
from app.schemas.cart import CartItemCreate

def add_to_cart(db: Session, user_id: int, item: CartItemCreate):
    db_item = db.query(CartItem).filter(
        CartItem.user_id == user_id,
        CartItem.product_id == item.product_id
    ).first()
    if db_item:
        db_item.quantity += item.quantity
        db_item.price = item.price
    else:
        db_item = CartItem(user_id=user_id, **item.dict())
        db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def get_cart(db: Session, user_id: int):
    return db.query(CartItem).filter(CartItem.user_id == user_id).all()

def remove_from_cart(db: Session, item_id: int, user_id: int):
    item = db.query(CartItem).filter(
        CartItem.id == item_id,
        CartItem.user_id == user_id
    ).first()
    if item:
        db.delete(item)
        db.commit()
    return item

def clear_cart(db: Session, user_id: int):
    db.query(CartItem).filter(CartItem.user_id == user_id).delete()
    db.commit()
