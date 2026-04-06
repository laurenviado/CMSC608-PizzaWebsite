# 🍕 Pizza Ordering System (Flet + FastAPI + SQLite)

A full-stack Python pizza ordering application with customer ordering flow and management dashboard.

---

## 🚀 Tech Stack

* **Frontend:** Flet (Python GUI framework)
* **Backend:** FastAPI
* **Database:** SQLite
* **ORM:** SQLModel

---

## 📁 Project Structure

```
CMSC608-PizzaWebsite/
├── backend/
│   ├── __init__.py
│   ├── main.py           # FastAPI app & endpoints
│   ├── database.py       # DB connection
│   ├── models.py         # SQLModel tables
│   ├── schemas.py        # Pydantic schemas
│   ├── seed_data.py      # DB seeding script
│   └── app.db            # SQLite database (auto-generated)
│
├── frontend/
│   ├── app.py            # Main Flet app
│   ├── assets/           # Images, icons
│   ├── screens/          # UI screens
│   │   ├── launch_screen.py
│   │   ├── customer_home_screen.py
│   │   ├── menu_screen.py
│   │   ├── cart_screen.py
│   │   ├── checkout_screen.py
│   │   ├── order_tracking_screen.py
│   │   ├── management_login_screen.py
│   │   ├── dashboard_screen.py
│   │   └── current_orders_screen.py
│   ├── theme/            # Color schemes
│   └── utils/            # API helper, order status utils
│
├── data/
│   └── pizza_sales.csv   # Seed data for menu items
│
├── run.ps1               # PowerShell startup script (Windows)
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Setup (Super Simple)

### 1. Clone the repo

```bash
git clone https://github.com/laurenviado/CMSC608-PizzaWebsite.git
cd CMSC608-PizzaWebsite
```

---

### 2. Create virtual environment

#### Mac/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

#### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

**Note:** Requirements include FastAPI, SQLModel, Uvicorn, Pandas, Flet, and more.

---

### 4. Create and seed the database

```bash
python -m backend.seed_data
```

This will:

* Create `backend/app.db`
* Load pizza menu data from `data/pizza_sales.csv`
* Create tables: `PizzaSale`, `Order`, `OrderItem`, `Review`

---

### 5. Run the app

#### Option A: Quick Start (Windows)

```bash
.\run.ps1
```

This PowerShell script will automatically start both the backend and frontend in separate windows.

#### Option B: Manual Start

**Terminal 1 - Backend:**
```bash
uvicorn backend.main:app --reload
```

**Terminal 2 - Frontend:**
```bash
python frontend/app.py
```

The backend will run at `http://127.0.0.1:8000` and the Flet frontend will open in a new window.

---

## 🎯 Features

### Customer Flow
1. **Launch Screen** - Choose between customer ordering or management login
2. **Menu Screen** - Browse pizzas by category, add to cart
3. **Cart Screen** - Review items, adjust quantities
4. **Checkout Screen** - Enter contact info, choose pickup/delivery
5. **Order Tracking** - Real-time order status updates

### Management Flow
1. **Management Login** - Secure login for staff
2. **Dashboard** - View stats (total orders, revenue, active orders)
3. **Current Orders** - Manage and update order statuses

---

## 📡 API Endpoints

### Menu
- `GET /pizzas` - Get all unique pizzas with pricing
- `GET /menu` - Alternative menu endpoint

### Orders
- `POST /orders` - Create a new order
- `GET /orders` - List all orders (filterable by status/type)
- `GET /orders/{order_id}` - Get specific order details

### Reviews
- `POST /reviews` - Submit a review for an order
- `GET /reviews` - Get all reviews (filterable by order_id)

### Dashboard
- `GET /dashboard/summary` - Get management dashboard stats

### Health Check
- `GET /` - API status check

---

## 🧠 Developer Notes

### 🔹 Import Rules (IMPORTANT)

Inside `backend/`, always use relative imports:

```python
from .database import engine
from .models import PizzaSale, Order, OrderItem, Review
from .schemas import OrderCreate, OrderRead
```

---

### 🔹 Run scripts correctly

Always run from project root:

```bash
python -m backend.seed_data
```

### 🔹 Frontend API Calls

The frontend uses `frontend/utils/api.py` to make HTTP requests to the backend:

```python
from utils.api import get, post
data = get("/pizzas")
order = post("/orders", order_data)
```

---

### 🔹 Database file

* Generated automatically:
  `backend/app.db`

* Safe to delete and regenerate anytime

---

## 👥 Team Workflow

Typical flow:

```bash
git pull
pip install -r requirements.txt
python -m backend.seed_data   # only needed first time or after reset
.\run.ps1                     # Windows: start both backend and frontend
```

Or manually:
```bash
uvicorn backend.main:app --reload  # Terminal 1
python frontend/app.py              # Terminal 2
```

---

## ❗ Troubleshooting

### ModuleNotFoundError

* Make sure you're running from project root
* Use `python -m backend.seed_data`
* Use relative imports (`.`)

---

### Database not updating

Delete and re-seed:

```bash
# Mac/Linux
rm backend/app.db
python -m backend.seed_data

# Windows
del backend\app.db
python -m backend.seed_data
```

### Port already in use

If port 8000 is already in use, change it:

```bash
uvicorn backend.main:app --reload --port 8001
```

Then update `frontend/utils/api.py` to use the new port.

---

## 🎉 You're Ready

Everything should work out-of-the-box after cloning!

### Quick Test:
1. Run `.\run.ps1` (Windows) or start backend + frontend manually
2. Click "Continue as Guest" on the launch screen
3. Browse the menu and add items to your cart
4. Complete checkout with pickup or delivery
5. Track your order in real-time

### Management Access:
- Click "Management Login" on the launch screen
- View dashboard with order statistics
- Manage current orders and update statuses

No extra downloads needed ✅
