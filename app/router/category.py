import random

from fastapi import APIRouter, Request, Depends
from fastapi.templating import Jinja2Templates

from app.auth.dependencies import get_current_user
from app.dao.dao import CategoryDAO
from app.models import User

router = APIRouter(
    prefix='/category',
    tags=['Category'],
    responses={404: {"description": "Not found"}},
)

templates = Jinja2Templates(directory='app/templates')

@router.get("/")
async def login_page(request: Request):
    categorys = await CategoryDAO.get_all()
    return templates.TemplateResponse(
        "category/list.html",
        {
            "request": request,
            "categorys": categorys,
        }
    )

