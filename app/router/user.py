import random

from fastapi import APIRouter, Request, Depends
from fastapi.templating import Jinja2Templates

from app.auth.dependencies import get_current_user
from app.models import User

router = APIRouter(
    tags=['User'],
    responses={404: {"description": "Not found"}},
)

templates = Jinja2Templates(directory='app/templates')

@router.get("/login/")
async def login_page(request: Request):
    return templates.TemplateResponse(
        "auth/login.html",
        {
            "request": request,
        }
    )

@router.get("/register/")
async def register_page(request: Request):
    return templates.TemplateResponse(
        "auth/register.html",
        {
            "request": request,
            "random": random.randint(1000, 9999),
        }
    )

@router.get("/profile/")
async def profile_page(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse(
        "auth/profile.html",
        {
            "request": request,
            "user": user
        }
    )
