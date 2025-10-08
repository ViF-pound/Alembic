from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.db import Base
from src.models.user_model import User
from src.models.comment_model import Comment


class Post(Base):
    __tablename__ = "post_table"

    id:Mapped[int] = mapped_column(primary_key=True)

    title:Mapped[str] = mapped_column()
    content:Mapped[str] # до 200 символов
    created_at:Mapped[str]

    user:Mapped["User"] = relationship(back_populates="posts", uselist=False)
    comments:Mapped[list["Comment"]] = relationship(back_populates="comments", uselist=True)