from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.router.auth import router as router_auth
from app.router.pages import router as router_page
from app.router.test import router as router_test

app = FastAPI()
templates = Jinja2Templates(directory='app/templates')

# Добавляем middleware для CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Разрешаем все источники
    allow_credentials=True,
    allow_methods=["*"],  # Разрешаем все методы
    allow_headers=["*"],  # Разрешаем все заголовки
)

app.mount('/static', StaticFiles(directory='app/static'), name='static')

@app.get("/")
def home_page(request: Request):
    return templates.TemplateResponse(
        "home.html",
        {
            "request": request,
        }
    )

app.include_router(router_auth)
app.include_router(router_test)
app.include_router(router_page)


 
