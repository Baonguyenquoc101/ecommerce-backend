from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.payment import PaymentCreate, PaymentRead
from app.core.database import SessionLocal
from app.crud import payment as crud_payment
from app.routers.user import get_current_user

router = APIRouter(prefix="/payments", tags=["Payments"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=PaymentRead, summary="Make a payment for an order")
def create_payment(payment: PaymentCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    new_payment = crud_payment.create_payment(db, current_user.id, payment)
    if not new_payment:
        raise HTTPException(status_code=404, detail="Order not found or unauthorized")
    return new_payment
