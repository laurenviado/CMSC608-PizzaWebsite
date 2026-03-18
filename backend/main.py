from fastapi import FastAPI
from sqlmodel import Session, select

from backend.database import create_db_and_tables, engine
from backend.models import Task
from backend.schemas import TaskCreate

app = FastAPI(title="Starter API")


@app.on_event("startup")
def on_startup() -> None:
    create_db_and_tables()


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Backend is running"}


@app.get("/tasks")
def get_tasks() -> list[Task]:
    with Session(engine) as session:
        return list(session.exec(select(Task)).all())


@app.post("/tasks")
def create_task(task_data: TaskCreate) -> Task:
    task = Task(title=task_data.title, completed=task_data.completed)
    with Session(engine) as session:
        session.add(task)
        session.commit()
        session.refresh(task)
        return task
