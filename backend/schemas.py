from typing import Optional, List
from sqlmodel import SQLModel
from datetime import datetime

class TaskCreate(SQLModel):
    title: str
    completed: bool = False


class TaskRead(SQLModel):
    id: Optional[int] = None
    title: str
    completed: bool = False

# --- order item ---

class OrderItemCreate(SQLModel):
    pizza_name: str
    pizza_size: str
    unit_price: float
    quantity: int
    special_instructions: Optional[str] = None

class OrderItemRead(OrderItemCreate):
    order_item_id: Optional[int] = None

# --- order ---

class OrderCreate(SQLModel):
    customer_name: str
    email: str
    phone: str
    order_type: str
    address_street: Optional[str] = None
    address_city: Optional[str] = None
    address_zip: Optional[str] = None
    subtotal: float
    discount_amount: float
    tax_amount: float
    delivery_fee: float
    total_amount: float
    items: List[OrderItemCreate]


class OrderRead(SQLModel):
    order_id: Optional[int]
    customer_name: str
    email: str
    phone: str
    order_type: str
    order_status: str
    subtotal: float
    discount_amount: float
    tax_amount: float
    delivery_fee: float
    total_amount: float
    created_at: datetime
    items: List[OrderItemRead] = []

# --- review ---

class ReviewCreate(SQLModel):
    order_id: int
    customer_name: str
    rating: int
    feedback: Optional[str] = None


class ReviewRead(SQLModel):
    review_id: Optional[int]
    order_id: int
    customer_name: str
    rating: int
    feedback: Optional[str] = None
    created_at: datetime