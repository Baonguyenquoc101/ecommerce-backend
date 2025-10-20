from pydantic import BaseModel, ConfigDict
from typing import List, Optional
from datetime import datetime
from app.schemas.cart import CartItemRead

class OrderItemBase(BaseModel):
    product_id: int
    quantity: int
    price: float

class OrderItemRead(OrderItemBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class OrderBase(BaseModel):
    total_price: float
    status: Optional[str] = "pending"

class OrderCreate(BaseModel):
    user_id: int

class OrderRead(OrderBase):
    id: int
    user_id: int
    created_at: datetime
    items: List[OrderItemRead] = [] 
    model_config = ConfigDict(from_attributes=True)
