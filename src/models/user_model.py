from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.db import Base
from src.models.post_model import Post
from src.models.comment_model import Comment


class User(Base):
    __tablename__ = "users_table"

    id:Mapped[int] = mapped_column(primary_key=True)

    username:Mapped[str] = mapped_column(unique=True)
    email:Mapped[str] = mapped_column(unique=True)
    created_at:Mapped[str]

    posts:Mapped[list["Post"]] = relationship(back_populates="user", uselist=True)
    comments:Mapped[list["Comment"]] = relationship(back_populates="user", uselist=True)

