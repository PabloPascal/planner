from sqlmodel import SQLModel, Session, create_engine
from models.events import Event
from contextlib import asynccontextmanager


database_file = "planner.db"
database_connection_str = f"sqlite:///{database_file}"
connection_args = {"check_same_thread" : False}
engine_url = create_engine(database_connection_str, echo=True, connect_args=connection_args)

def conn():
    SQLModel.metadata.create_all(engine_url)


def getSession():
    with Session(engine_url) as session:
        yield session

