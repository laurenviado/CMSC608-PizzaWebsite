from fastapi import FastAPI
from sqlmodel import Session, select
from .database import engine
from .models import PizzaSale

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Pizza API is running"}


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