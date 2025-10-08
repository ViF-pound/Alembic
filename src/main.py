from fastapi import FastAPI

from src.db import Base, engine


app = FastAPI()

@app.post("/create_db")
def create_db():

    Base.metadata.create_all(engine)