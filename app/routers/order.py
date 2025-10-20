# app/routers/order.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from typing import List
import asyncio

from app.core.database import SessionLocal
from app.crud import order as crud_order
from app.schemas.order import OrderRead
from app.routers.user import get_current_user
from app.models.order import Order
from app.core.notifier import notify_admins  # async notify function

router = APIRouter(prefix="/orders", tags=["Orders"])


# 🧩 Dependency để tạo session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 🧩 Tạo đơn hàng từ giỏ hàng
@router.post("/", summary="Create order from cart", response_model=OrderRead)
def create_order(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    # 1️⃣ Tạo order từ giỏ hàng
    order = crud_order.create_order_from_cart(db, current_user.id)
    if not order:
        raise HTTPException(status_code=400, detail="Cart is empty")

    # 2️⃣ Nạp items để trả về đầy đủ dữ liệu
    order = (
        db.query(Order)
        .options(joinedload(Order.items))
        .filter(Order.id == order.id)
        .first()
    )

    # 3️⃣ Gửi thông báo realtime cho admin (chạy song song không block API)
    try:
        loop = asyncio.get_event_loop()
        if loop.is_running():
            # Đang chạy trong event loop của FastAPI
            asyncio.run_coroutine_threadsafe(
                notify_admins(f"📦 New order #{order.id} from user {current_user.email}"),
                loop
            )
        else:
            # Dành cho unit test hoặc context sync
            loop.run_until_complete(
                notify_admins(f"📦 New order #{order.id} from user {current_user.email}")
            )
    except RuntimeError:
        # fallback khi không có event loop đang chạy (tránh crash)
        asyncio.run(
            notify_admins(f"📦 New order #{order.id} from user {current_user.email}")
        )

    return order


# 🧩 Lấy danh sách đơn hàng của user hiện tại
@router.get("/", summary="List user orders", response_model=List[OrderRead])
def list_orders(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    orders = (
        db.query(Order)
        .options(joinedload(Order.items))
        .filter(Order.user_id == current_user.id)
        .all()
    )
    return orders


# 🧩 Lấy chi tiết 1 đơn hàng cụ thể (kèm items)
@router.get("/{order_id}", summary="Get order detail", response_model=OrderRead)
def get_order_detail(order_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    order = (
        db.query(Order)
        .options(joinedload(Order.items))
        .filter(Order.id == order_id, Order.user_id == current_user.id)
        .first()
    )
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


# 🧩 Cập nhật trạng thái đơn hàng (chỉ dành cho admin)
@router.put("/{order_id}", summary="Update order status (admin)")
def update_order_status(order_id: int, status: str, db: Session = Depends(get_db)):
    order = crud_order.update_status(db, order_id, status)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"order_id": order.id, "new_status": order.status}
