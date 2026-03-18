# Python App Skeleton (Flet + FastAPI + SQLite)

This project is a starter skeleton for a Python-based application with:

- **Flet** for the frontend UI
- **FastAPI** for the backend API
- **SQLite** for local database storage
- **SQLModel** for models and database access

It is designed so teammates can clone the repo, create a virtual environment, install dependencies, and get both the frontend and backend running quickly.

---

## Project Structure

```text
python_flet_fastapi_skeleton/
├── backend/
│   ├── __init__.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
├── frontend/
│   ├── __init__.py
│   └── app.py
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 1. Clone the repository

```bash
git clone <your-repo-url>
cd <your-repo-folder>
```

---

## 2. Create and activate a virtual environment

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows (PowerShell)

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

---

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Run the backend

From the project root:

```bash
uvicorn backend.main:app --reload
```

The backend will run at:

```text
http://127.0.0.1:8000
```

You can test it in the docs page:

```text
http://127.0.0.1:8000/docs
```

---

## 5. Run the frontend

Open a second terminal in the same project folder, activate the virtual environment again, then run:

```bash
python frontend/app.py
```

---

## 6. What this starter app does

This starter project includes a very small task list example:

- The **FastAPI backend** stores tasks in SQLite
- The **Flet frontend** displays tasks and allows users to add a new one

This is just a skeleton so the team can start building real features on top of it.

---

## 7. SQLite notes

- SQLite is stored locally as a file named `app.db`
- The DB file is created automatically when the backend starts
- For now, the DB is kept out of git using `.gitignore`

---

## 8. Recommended workflow for teammates

1. Pull the latest changes
2. Create/activate the virtual environment
3. Install dependencies from `requirements.txt`
4. Start the backend
5. Start the frontend
6. Build features in separate branches

---

## 9. Helpful commands

### Freeze dependencies after installing something new

```bash
pip freeze > requirements.txt
```

### Run backend with reload

```bash
uvicorn backend.main:app --reload
```

### Run frontend

```bash
python frontend/app.py
```

---

## 10. First suggested next steps

- Add more database models
- Add CRUD endpoints for your real entities
- Replace the sample task UI with your actual app screens
- Add environment variables/config later if needed
- Add tests once the main structure is stable

---

## 11. Common issues

### `ModuleNotFoundError`
Make sure you:
- activated the virtual environment
- installed dependencies with `pip install -r requirements.txt`
- are running commands from the project root

### Frontend cannot reach backend
Make sure the FastAPI server is running on:

```text
http://127.0.0.1:8000
```

### SQLite file not showing up
The `app.db` file is created only after the backend starts and initializes the database.

---

## 12. Git setup for an empty GitHub repo

If this project is being added to a brand new empty GitHub repo:

```bash
git init
git add .
git commit -m "Initial skeleton project"
git branch -M main
git remote add origin <your-repo-url>
git push -u origin main
```

---

## 13. Team note

Try to keep the architecture split like this:

- **frontend/** = Flet UI
- **backend/** = API + database logic

That separation will make the project easier to maintain and easier to scale later.
