from typing import Optional
from sqlmodel import SQLModel, Field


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