from pathlib import Path
import pandas as pd
from sqlmodel import Session, delete

from .database import engine, create_db_and_tables
from .models import PizzaSale

ROOT_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT_DIR / "data" / "pizza_sales.csv"


def main():
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"Could not find CSV at: {CSV_PATH}")

    create_db_and_tables()

    df = pd.read_csv(CSV_PATH)

    with Session(engine) as session:
        # Optional: clear old rows before re-importing
        session.exec(delete(PizzaSale))
        session.commit()

        for row in df.to_dict(orient="records"):
            sale = PizzaSale(
                pizza_id=row["pizza_id"],
                order_id=int(row["order_id"]),
                pizza_name_id=row["pizza_name_id"],
                quantity=int(row["quantity"]),
                order_date=str(row["order_date"]),
                order_time=str(row["order_time"]),
                unit_price=float(row["unit_price"]),
                total_price=float(row["total_price"]),
                pizza_size=str(row["pizza_size"]),
                pizza_category=str(row["pizza_category"]),
                pizza_ingredients=str(row["pizza_ingredients"]),
                pizza_name=str(row["pizza_name"]),
            )
            session.add(sale)

        session.commit()

    print("Database created and seeded successfully.")


if __name__ == "__main__":
    main()