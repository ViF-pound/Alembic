from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from src.config import config


engine = create_engine(url = config.env_data.db_url, echo = True)
session = sessionmaker(engine)

async def get_session():
    async with session() as session:
        yield session

class Base(DeclarativeBase):
    ...