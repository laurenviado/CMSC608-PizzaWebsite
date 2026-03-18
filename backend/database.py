from sqlmodel import SQLModel, create_engine

SQLITE_FILE_NAME = "backend/app.db"
DATABASE_URL = f"sqlite:///{SQLITE_FILE_NAME}"

engine = create_engine(DATABASE_URL, echo=False)


def create_db_and_tables() -> None:
    SQLModel.metadata.create_all(engine)
