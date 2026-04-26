from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select
from typing import List, Optional
from datetime import datetime

from .database import engine, create_db_and_tables
from .models import PizzaSale, Order, OrderItem, Review
from .schemas import OrderCreate, OrderItemCreate, OrderItemRead, OrderRead, ReviewCreate, ReviewRead

app = FastAPI()

def get_auto_status(order: Order) -> str:
    if order.order_status in ["completed", "cancelled"]:
        return order.order_status

    created_at = order.created_at
    order_type = (order.order_type or "pickup").lower()

    if not created_at:
        return "placed"

    elapsed_minutes = (datetime.utcnow() - created_at).total_seconds() / 60

    if order_type == "pickup":
        if elapsed_minutes < 2:
            return "placed"
        elif elapsed_minutes < 4:
            return "preparing"
        else:
            return "ready"

    if elapsed_minutes < 2:
        return "placed"
    elif elapsed_minutes < 4:
        return "preparing"
    elif elapsed_minutes < 6:
        return "out_for_delivery"
    else:
        return "delivered"

# flet and fast api work on different ports,
# this is used to prevent requests from being blocked
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()


# --- health check ---
@app.get("/")
def root():
    return {"message": "Pizza API is running"}


# --- menu ---

@app.get("/pizzas")
def get_pizzas():
    with Session(engine) as session:
        rows = session.exec(select(PizzaSale)).all()
        seen = {}
        for row in rows:
            key = (row.pizza_name, row.pizza_size)
            if key not in seen:
                seen[key] = {
                    "pizza_name": row.pizza_name,
                    "pizza_size": row.pizza_size,
                    "pizza_category": row.pizza_category,
                    "pizza_ingredients": row.pizza_ingredients,
                    "unit_price": row.unit_price,
                }
        return list(seen.values())


# --- helper to build OrderRead inside a session ---

def _build_order_read(order: Order) -> OrderRead:
    auto_status = get_auto_status(order)

    return OrderRead(
        order_id=order.order_id,
        customer_name=order.customer_name,
        email=order.email,
        order_status=get_auto_status(order),
        phone=order.phone,
        order_type=order.order_type,
        # order_status=auto_status, 
        subtotal=order.subtotal,
        discount_amount=order.discount_amount,
        tax_amount=order.tax_amount,
        delivery_fee=order.delivery_fee,
        total_amount=order.total_amount,
        created_at=order.created_at,
        items=[
            OrderItemRead(
                order_item_id=i.order_item_id,
                pizza_name=i.pizza_name,
                pizza_size=i.pizza_size,
                unit_price=i.unit_price,
                quantity=i.quantity,
                special_instructions=i.special_instructions,
            )
            for i in order.items
        ],
    )


# --- orders ---

@app.post("/orders", response_model=OrderRead)
def create_order(order_data: OrderCreate):
    # place a new order with line items
    with Session(engine) as session:
        order = Order(
            customer_name=order_data.customer_name,
            email=order_data.email,
            phone=order_data.phone,
            order_type=order_data.order_type,
            address_street=order_data.address_street,
            address_city=order_data.address_city,
            address_zip=order_data.address_zip,
            subtotal=order_data.subtotal,
            discount_amount=order_data.discount_amount,
            tax_amount=order_data.tax_amount,
            delivery_fee=order_data.delivery_fee,
            total_amount=order_data.total_amount,
            order_status="placed",          
            created_at=datetime.utcnow() 
        )
        session.add(order)
        session.flush()

        for item_data in order_data.items:
            item = OrderItem(order_id=order.order_id, **item_data.dict())
            session.add(item)

        session.commit()
        session.refresh(order)
        return _build_order_read(order)


@app.get("/orders", response_model=List[OrderRead])
def get_orders(status: Optional[str] = None, order_type: Optional[str] = None):
    # list all orders / optionally filter by status or order_type
    with Session(engine) as session:
        query = select(Order)
        if status:
            query = query.where(Order.order_status == status)
        if order_type:
            query = query.where(Order.order_type == order_type)
        orders = session.exec(query).all()
        return [_build_order_read(o) for o in orders]


@app.get("/orders/{order_id}", response_model=OrderRead)
def get_order(order_id: int):
    # get a single order by id including its items
    with Session(engine) as session:
        order = session.get(Order, order_id)
        if not order:
            raise HTTPException(status_code=404, detail="Order not found")
        return _build_order_read(order)


# --- reviews ---

@app.post("/reviews", response_model=ReviewRead)
def submit_review(review_data: ReviewCreate):
    # submit a review for a completed order
    with Session(engine) as session:
        order = session.get(Order, review_data.order_id)
        if not order:
            raise HTTPException(status_code=404, detail="Order not found")

        review = Review(**review_data.dict())
        session.add(review)
        session.commit()
        session.refresh(review)
        return review


@app.get("/reviews", response_model=List[ReviewRead])
def get_reviews(order_id: Optional[int] = None):
    # get all reviews / optionally filter by order_id
    with Session(engine) as session:
        query = select(Review)
        if order_id:
            query = query.where(Review.order_id == order_id)
        return session.exec(query).all()
    

@app.get("/reviews/summary")
def get_review_summary(pizza_name: str):
    with Session(engine) as session:

        reviews = session.exec(
            select(Review.rating)
            .join(OrderItem, Review.order_id == OrderItem.order_id)
            .where(OrderItem.pizza_name == pizza_name)
        ).all()

        if not reviews:
            return {"avg_rating": 0, "total_reviews": 0}

        return {
            "avg_rating": sum(reviews) / len(reviews),
            "total_reviews": len(reviews)
        }

# --- management dashboard ---

@app.get("/dashboard/summary")
def dashboard_summary():
    # returns aggregate stats for the management dashboard
    with Session(engine) as session:
        orders = session.exec(select(Order)).all()

        active_statuses = {"placed", "preparing", "out_for_delivery", "ready"}
        status_counts = {}
        for o in orders:
            status_counts[o.order_status] = status_counts.get(o.order_status, 0) + 1

        recent_orders = sorted(orders, key=lambda o: o.created_at, reverse=True)[:10]

        return {
            "total_orders": len(orders),
            "total_revenue": sum(o.total_amount for o in orders),
            "pickup_count": sum(1 for o in orders if o.order_type == "pickup"),
            "delivery_count": sum(1 for o in orders if o.order_type == "delivery"),
            "active_orders": sum(1 for o in orders if o.order_status in active_statuses),
            "orders_by_status": status_counts,
            "recent_orders": [
                {
                    "order_id": o.order_id,
                    "customer_name": o.customer_name,
                    "order_type": o.order_type,
                    "total_amount": o.total_amount,
                    "order_status": o.order_status,
                    "created_at": o.created_at,
                }
                for o in recent_orders
            ],
        }


# --- misc ---

@app.get("/sales/count")
def sales_count():
    with Session(engine) as session:
        sales = session.exec(select(PizzaSale)).all()
        return {"count": len(sales)}


@app.get("/menu")
def get_menu():
    with Session(engine) as session:
        rows = session.exec(select(PizzaSale)).all()

    grouped = {}

    for row in rows:
        name = row.pizza_name

        if name not in grouped:
            grouped[name] = {
                "pizza_name": row.pizza_name,
                "pizza_category": row.pizza_category,
                "pizza_ingredients": row.pizza_ingredients,
                "sizes": []
            }

        size_entry = {
            "pizza_size": row.pizza_size,
            "unit_price": row.unit_price,
        }

        if size_entry not in grouped[name]["sizes"]:
            grouped[name]["sizes"].append(size_entry)

    menu = list(grouped.values())
    menu.sort(key=lambda x: x["pizza_name"])

    for item in menu:
        item["sizes"].sort(key=lambda s: s["pizza_size"])

    return menu

@app.patch("/orders/{order_id}/status")
def update_order_status(order_id: int, status: dict):
    with Session(engine) as session:
        order = session.get(Order, order_id)
        if not order:
            raise HTTPException(status_code=404, detail="Order not found")

        order.order_status = status["order_status"]
        session.add(order)
        session.commit()
        session.refresh(order)

        return order