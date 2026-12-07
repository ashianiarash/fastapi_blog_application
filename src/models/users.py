
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, DateTime, func
from database.databse import Base
from datetime import datetime
from .posts import Post

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
        autoincrement=True
    )

    username: Mapped[str] = mapped_column(
        String(100),
        index=True,
        nullable=False,
        unique=True
    )

    email: Mapped[str] = mapped_column(
        String(255),
        index=True,
        nullable=False,
        unique=True
    )

    hashed_password: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    image_file: Mapped[str | None] = mapped_column(
        String,
        nullable=True,
        default=None
    )

    posts: Mapped[list["Post"]] = relationship(
        back_populates="author"
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    @property
    def image_path(self):
        if self.image_file:
            return f"/media/profile_pics/{self.image_file}"

        return "/statics/profile_pics/default.jpg"
