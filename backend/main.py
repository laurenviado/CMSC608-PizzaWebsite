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


@app.get("/sales/sample")
def sales_sample():
    with Session(engine) as session:
        rows = session.exec(select(PizzaSale).limit(5)).all()
        return rows