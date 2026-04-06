from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime

class PizzaSale(SQLModel, table=True):
    row_id: Optional[int] = Field(default=None, primary_key=True)

    pizza_id: str
    order_id: int
    pizza_name_id: str
    quantity: int
    order_date: str
    order_time: str
    unit_price: float
    total_price: float
    pizza_size: str
    pizza_category: str
    pizza_ingredients: str
    pizza_name: str

class Order(SQLModel, table=True):
    order_id: Optional[int] = Field(default=None, primary_key=True)
    customer_name: str
    email: str
    phone: str
    order_type: str  # "pickup" or "delivery"
    address_street: Optional[str] = None
    address_city: Optional[str] = None
    address_zip: Optional[str] = None
    subtotal: float
    discount_amount: float
    tax_amount: float
    delivery_fee: float
    total_amount: float
    order_status: str = "placed"
    created_at: datetime = Field(default_factory=datetime.utcnow)

    items: List["OrderItem"] = Relationship(back_populates="order")
    reviews: List["Review"] = Relationship(back_populates="order")


class OrderItem(SQLModel, table=True):
    order_item_id: Optional[int] = Field(default=None, primary_key=True)
    order_id: int = Field(foreign_key="order.order_id")
    pizza_name: str
    pizza_size: str
    unit_price: float
    quantity: int
    special_instructions: Optional[str] = None

    order: Optional[Order] = Relationship(back_populates="items")

class Review(SQLModel, table=True):
    review_id: Optional[int] = Field(default=None, primary_key=True)
    order_id: int = Field(foreign_key="order.order_id")
    customer_name: str
    rating: int  # 1–5
    feedback: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

    order: Optional[Order] = Relationship(back_populates="reviews")