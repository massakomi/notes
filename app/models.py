import glob
import os
from typing import Text

from sqlalchemy import ForeignKey, text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base, str_uniq


class Note(Base):
    title: Mapped[str]
    content: Mapped[Text]
    style: Mapped[str | None]
    pinned: Mapped[bool] = mapped_column(default=False, server_default=text("'false'"))
    category_id: Mapped[int | None] = mapped_column(ForeignKey('categorys.id'))
    category: Mapped["Category"] = relationship(
        "Category",
        back_populates="notes",
        lazy="joined"
    )

    @staticmethod
    def find_note_image(id):
        image_mask = os.getcwd() + '/app/static/images/' + str(id) + '.*'
        files = glob.glob(image_mask)
        image = None
        if len(files):
            image = '/static/images/' + os.path.basename(files[0])
        return image

    @staticmethod
    def remove_note_image(id):
        image_mask = os.getcwd() + '/app/static/images/' + str(id) + '.*'
        files = glob.glob(image_mask)
        if len(files):
            os.remove(files[0])

    @staticmethod
    def save_note_image(image, id):
        if image.filename:
            ext = os.path.splitext(image.filename)[1]
            path = os.getcwd() + '/app/static/images/' + str(id) + ext
            contents = image.file.read()
            with open(path, 'wb') as f:
                f.write(contents)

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
