from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.db import Base
from src.models.user_model import User
from src.models.post_model import Post


class Comment(Base):
    __tablename__ = "comment_table"

    id:Mapped[int] = mapped_column(primary_key=True)

    text:Mapped[str] = mapped_column # до 500 символов
    create_at:Mapped[str]

    user:Mapped["User"] = relationship(back_populates="comments", uselist=False)
    post:Mapped["Post"] = relationship(back_populates="comments", uselist=False)