# 🍕 Pizza Sales App (Flet + FastAPI + SQLite)

This is a full-stack Python project that analyzes pizza sales data using a shared dataset.

---

## 🚀 Tech Stack

* Frontend: Flet
* Backend: FastAPI
* Database: SQLite
* ORM: SQLModel

---

## 📁 Project Structure

```id="tree1"
your-project/
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── seed_data.py
│   └── app.db        # auto-generated
│
├── frontend/
│   └── app.py
│
├── data/
│   └── pizza_sales.csv   # already included ✅
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Setup (Super Simple)

### 1. Clone the repo

```id="cmd1"
git clone https://github.com/YOUR-USERNAME/YOUR-REPO.git
cd YOUR-REPO
```

---

### 2. Create virtual environment

#### Mac/Linux

```id="cmd2"
python3 -m venv venv
source venv/bin/activate
```

#### Windows

```id="cmd3"
python -m venv venv
venv\Scripts\activate
```

---

### 3. Install dependencies

```id="cmd4"
pip install -r requirements.txt
```

---

### 4. Create and seed the database

```id="cmd5"
python -m backend.seed_data
```

This will:

* create `backend/app.db`
* load all pizza sales data into SQLite

---

### 5. Run the backend

```id="cmd6"
uvicorn backend.main:app --reload
```

Open:

```id="cmd7"
http://127.0.0.1:8000
```

Try:

* `/sales/count`
* `/sales/sample`

---

### 6. Run the frontend

```id="cmd8"
python frontend/app.py
```

---

## 🧠 Developer Notes

### 🔹 Import Rules (IMPORTANT)

Inside `backend/`, always use:

```id="imp1"
from .database import engine
from .models import PizzaSale
```

---

### 🔹 Run scripts correctly

Always run from root:

```id="run1"
python -m backend.seed_data
```

---

### 🔹 Database file

* Generated automatically:
  `backend/app.db`

* Safe to delete and regenerate anytime

---

## 👥 Team Workflow

Typical flow:

```id="flow1"
git pull
pip install -r requirements.txt
python -m backend.seed_data   # only needed first time or after reset
uvicorn backend.main:app --reload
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

```id="fix1"
rm backend/app.db
python -m backend.seed_data
```

---

## 🎉 You're Ready

Everything should work out-of-the-box after cloning.

No extra downloads needed ✅
