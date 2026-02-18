from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from .product import ProductResponse

class OrderItemBase(BaseModel):
    product_id: int
    quantity: int
    unit_price: float

class OrderItemCreate(OrderItemBase):
    total_price: float

class OrderItemResponse(OrderItemBase):
    id: int
    total_price: float
    product: Optional[ProductResponse] = None

    class Config:
        from_attributes = True

class OrderBase(BaseModel):
    shipping_address: Optional[str] = None
    phone_number: Optional[str] = None
    notes: Optional[str] = None

class OrderCreate(OrderBase):
    order_items: List[OrderItemCreate]

class OrderUpdate(BaseModel):
    status: Optional[str] = None
    payment_status: Optional[str] = None
    shipping_address: Optional[str] = None
    notes: Optional[str] = None

class OrderResponse(OrderBase):
    id: int
    user_id: int
    order_number: str
    total_amount: float
    status: str
    payment_status: str
    payment_method: Optional[str] = None
    khqr_transaction_id: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    order_items: List[OrderItemResponse] = []

    class Config:
        from_attributes = True

class KHQRPaymentRequest(BaseModel):
    order_id: int
    amount: float
    user_id: int

class KHQRPaymentResponse(BaseModel):
    success: bool
    khqr_data: Optional[str] = None
    qr_code_url: Optional[str] = None
    transaction_id: Optional[str] = None
    message: str
