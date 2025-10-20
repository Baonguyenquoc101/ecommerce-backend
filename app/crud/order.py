from sqlalchemy.orm import Session, joinedload
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.cart_item import CartItem

def create_order_from_cart(db: Session, user_id: int):
    cart_items = db.query(CartItem).filter(CartItem.user_id == user_id).all()
    if not cart_items:
        return None

    total_price = sum(i.price * i.quantity for i in cart_items)
    order = Order(user_id=user_id, total_price=total_price)
    db.add(order)
    db.commit()
    db.refresh(order)

    for i in cart_items:
        item = OrderItem(order_id=order.id, product_id=i.product_id, quantity=i.quantity, price=i.price)
        db.add(item)
    db.commit()

    db.query(CartItem).filter(CartItem.user_id == user_id).delete()
    db.commit()

    db.refresh(order)
    return order


def get_orders(db: Session, user_id=None, status=None):
    query = db.query(Order).options(joinedload(Order.items))
    if user_id:
        query = query.filter(Order.user_id == user_id)
    if status:
        query = query.filter(Order.status == status)
    return query.all()


def update_status(db: Session, order_id: int, new_status: str):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        return None
    order.status = new_status
    db.commit()
    db.refresh(order)
    return order
