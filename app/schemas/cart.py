from pydantic import BaseModel, ConfigDict
from typing import Optional

class CartItemBase(BaseModel):
    product_id: int
    quantity: int
    price: float

class CartItemCreate(CartItemBase):
    pass

class CartItemRead(CartItemBase):
    id: int
    user_id: int
    model_config = ConfigDict(from_attributes=True)
