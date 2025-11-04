from typing import Text

from sqlalchemy import ForeignKey, text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base, str_uniq


class Note(Base):
    title: Mapped[str]
    content: Mapped[Text]
    pinned: Mapped[bool] = mapped_column(default=False, server_default=text("'false'"))
    category_id: Mapped[int | None] = mapped_column(ForeignKey('categorys.id'))
    category: Mapped["Category"] = relationship(
        "Category",
        back_populates="notes",
        lazy="joined"
    )

class Category(Base):
    title: Mapped[str]
    order: Mapped[int] = mapped_column(default=0, server_default=text("0"))
    notes: Mapped[list["Note"]] = relationship(
        "Note",
        back_populates="category",
        cascade="all, delete-orphan"
    )



class Role(Base):
    name: Mapped[str_uniq]
    users: Mapped[list["User"]] = relationship(back_populates="role")

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, name={self.name})"


class User(Base):
    phone_number: Mapped[str_uniq]
    first_name: Mapped[str]
    last_name: Mapped[str]
    email: Mapped[str_uniq]
    password: Mapped[str]
    role_id: Mapped[int] = mapped_column(ForeignKey('roles.id'), default=1, server_default=text("1"))
    role: Mapped["Role"] = relationship("Role", back_populates="users", lazy="joined")
    # blogs: Mapped[list["Blog"]] = relationship(
    #     back_populates="user"  # Должно совпадать с именем в модели Blogs
    # )

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id})"
