import asyncio

from fastapi import FastAPI, Request, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.responses import JSONResponse

from app.auth.dependencies import get_current_user
from app.models import User
from app.router.auth import router as router_auth
from app.router.pages import router as router_page
from app.router.user import router as router_user
from app.router.category import router as router_category

app = FastAPI()
templates = Jinja2Templates(directory='app/templates')

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount('/static', StaticFiles(directory='app/static'), name='static')

@app.exception_handler(Exception)
async def internal_server_error_handler(request: Request, e: Exception):
    return JSONResponse(
        status_code=500,
        content={"msg": str(e)},
    )

@app.get("/")
def home_page(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse(
        "home.html",
        {
            "request": request,
            "user": user,
        }
    )

app.include_router(router_auth)
app.include_router(router_user)
app.include_router(router_page)
app.include_router(router_category)


 
