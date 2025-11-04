import clickhouse_connect
import redis
from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from pymongo import MongoClient

from app.dao.test_clickhouse import test_clickhouse_all
from app.dao.test_mongo import test_mongo_all
from app.dao.test_redis import test_redis_all

router = APIRouter(tags=['Test'])

templates = Jinja2Templates(directory='app/templates')


@router.get('/redis/')
async def test_redis(request: Request):
    client = redis.StrictRedis(
        host='localhost',
        port=6380,
        decode_responses=True
    )
    try:
        output = test_redis_all(client)
        client.close()
    except Exception as e:
        raise Exception("Exception: ", e)

    return templates.TemplateResponse(
        "test.html", output | {"request": request}
    )


@router.get('/mongo/')
async def test_mongo(request: Request):
    client = MongoClient('localhost', 27018)
    try:
        output = test_mongo_all(client)
        client.close()
    except Exception as e:
        raise Exception("Exception: ", e)

    return templates.TemplateResponse(
        "test.html", output | {"request": request}
    )


# https://clickhouse.com/docs/integrations/python
@router.get('/clickhouse/')
async def test_clickhouse(request: Request):
    try:
        client = clickhouse_connect.get_client(
            host='localhost',
            interface='http',
            port=8124,
            password='123456'
        )
        output = test_clickhouse_all(client)
    except Exception as e:
        raise Exception("Exception: ", e)

    return templates.TemplateResponse(
        "test.html", output | {"request": request}
    )

