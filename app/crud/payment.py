from sqlalchemy.orm import Session
from app.models.payment import Payment
from app.models.order import Order
from random import choice

def create_payment(db: Session, user_id: int, payment_data):
    # Kiểm tra đơn hàng tồn tại
    order = db.query(Order).filter(Order.id == payment_data.order_id, Order.user_id == user_id).first()
    if not order:
        return None

    # Giả lập cổng thanh toán (ngẫu nhiên success/fail)
    status = choice(["success", "failed"])
    payment = Payment(
        order_id=payment_data.order_id,
        user_id=user_id,
        amount=payment_data.amount,
        method=payment_data.method,
        status=status,
    )
    db.add(payment)
    db.commit()
    db.refresh(payment)

    # Nếu thành công thì cập nhật trạng thái order
    if status == "success":
        order.status = "paid"
        db.commit()

    return payment
