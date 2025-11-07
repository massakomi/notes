from typing import List, Any, Dict

from loguru import logger
from pydantic import BaseModel
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import update as sqlalchemy_update, delete as sqlalchemy_delete, select

from app.database import connection


# https://habr.com/ru/companies/amvera/articles/850470/

class BaseDAO:
    model = None


    # - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
    # ADD методы
    @classmethod
    @connection
    async def add(cls, session: AsyncSession, **values):
        new_instance = cls.model(**values)
        await cls.__add_instance(session, new_instance)
        return new_instance.id

    @classmethod
    @connection
    async def add_values(cls, session: AsyncSession, values: BaseModel):
        values_dict = values.model_dump(exclude_unset=True)
        new_instance = cls.model(**values_dict)
        return await cls.__add_instance(session, new_instance)

    @classmethod
    @connection
    async def add_many(cls, session: AsyncSession, instances: List[Dict[str, Any]]):
        new_instances = [cls.model(**values) for values in instances]
        session.add_all(new_instances)
        return cls.__save(session, new_instances)

    # - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
    # DELETE методы
    @classmethod
    @connection
    async def delete(cls, session: AsyncSession, id: int):
        obj = await session.get(cls.model, id)
        if not obj:
            print(f"Запись не найдена")
            return False
        await session.delete(obj)
        return await cls.__save(session, True)

    # - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
    # UPDATE методы
    @classmethod
    async def update_by_id(cls, id: int, **values):
        # filter_dict = filters.model_dump(exclude_unset=True)
        # values_dict = values.model_dump(exclude_unset=True)
        # logger.info(f"Обновление записей {cls.model.__name__} по фильтру: {filter_dict} с параметрами: {values_dict}")
        query = (
            sqlalchemy_update(cls.model)
            .filter_by(id=id)
            .values(values)
            #.execution_options(synchronize_session="fetch")
        )
        return await cls.execute_commit(query=query)

    # - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
    # SELECT методы
    @classmethod
    @connection
    async def find_one_or_none_by_id(cls, session: AsyncSession, data_id: int):
        logger.info(f"Поиск {cls.model.__name__} с ID: {data_id}")
        query = select(cls.model).filter_by(id=data_id)
        result = await session.execute(query)
        return result.scalar_one_or_none()

    @classmethod
    @connection
    async def find_one_or_none(cls, session: AsyncSession, filters: BaseModel):
        filter_dict = filters.model_dump(exclude_unset=True)
        query = select(cls.model).filter_by(**filter_dict)
        result = await session.execute(query)
        return result.scalar_one_or_none()

    @classmethod
    @connection
    async def find_all(cls, session: AsyncSession, filters: BaseModel | None):
        if filters:
            filter_dict = filters.model_dump(exclude_unset=True)
        else:
            filter_dict = {}
        logger.info(f"Поиск всех записей {cls.model.__name__} по фильтрам: {filter_dict}")
        try:
            query = select(cls.model).filter_by(**filter_dict)
            result = await session.execute(query)
            records = result.scalars().all()
            logger.info(f"Найдено {len(records)} записей.")
            return records
        except SQLAlchemyError as e:
            logger.error(f"Ошибка при поиске всех записей по фильтрам {filter_dict}: {e}")
            raise

    # - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
    # Общие системные методы
    @classmethod
    @connection
    async def execute_all(cls, session: AsyncSession, query):
        result = await session.execute(query)
        records = result.scalars().all()
        return records

    @classmethod
    @connection
    async def execute_commit(cls, session: AsyncSession, query):
        try:
            result = await session.execute(query)
            await session.commit()
            # logger.info(f"Обновлено {result.rowcount} записей.")
            return result.rowcount
        except SQLAlchemyError as e:
            await session.rollback()
            # logger.error(f"Ошибка при обновлении записей: {e}")
            raise e

    @classmethod
    async def __add_instance(cls, session: AsyncSession, new_instance):
        session.add(new_instance)
        return await cls.__save(session, new_instance)

    @classmethod
    async def __save(cls, session: AsyncSession, return_value):
        try:
            await session.commit()
        except SQLAlchemyError as e:
            await session.rollback()
            raise e
        return return_value