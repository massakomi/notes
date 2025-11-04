from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.dao.base import BaseDAO
from app.database import connection
from app.models import Note, Category, User, Role


class NoteDAO(BaseDAO):
    model = Note

    @classmethod
    async def get_all(cls, category_id = None):
        query = select(cls.model).order_by(cls.model.pinned.desc(), cls.model.created_at.desc())
        if category_id:
            query = query.filter_by(category_id=category_id)
        return await cls.execute_all(query=query)


class CategoryDAO(BaseDAO):
    model = Category

    @classmethod
    async def get_all(cls):
        query = select(cls.model).order_by(cls.model.title)
        return await cls.execute_all(query=query)



class UsersDAO(BaseDAO):
    model = User


class RoleDAO(BaseDAO):
    model = Role
