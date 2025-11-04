import random
import shutil
from typing import Annotated

from fastapi import APIRouter, Request, Body, Form, Query, Path, Cookie, Header, File, UploadFile, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field
from fastapi.responses import RedirectResponse, HTMLResponse, JSONResponse

from app.auth.dependencies import get_current_user
from app.dao.dao import NoteDAO, CategoryDAO
from app.database import connection
from app.models import User

router = APIRouter(tags=['Notes'])

templates = Jinja2Templates(directory='app/templates')


@router.get('/notes/')
async def notes(
        request: Request,
        category_id: int | None = None,
        user: User = Depends(get_current_user)
        # tag: str | None = None,
        # page: int = 1,
        # page_size: int = 3,
):

    notes = await NoteDAO.get_all(
        category_id=category_id,
        # tag=tag,
        # page=page,
        # page_size=page_size
    )
    categorys = await CategoryDAO.get_all()
    return templates.TemplateResponse(
        "notes.html",
        {
            "request": request,
            "note": {},
            "user": user,
            "notes": notes,
            "categorys": categorys,
            "filters": {
                # "author_id": author_id,
                # "tag": tag,
            }
        }
    )


class NoteAdd(BaseModel):
    title: str = Field(title="Note title", min_length=2)
    content: Annotated[str, Field(min_length=2)]
    category_id: int

class NoteDelete(BaseModel):
    id: int = Field(title="Query string", gt=0, le=100)
    model_config = {
        "extra": "forbid",
        "json_schema_extra": {
            "examples": [
                {
                    "id": 1
                }
            ]
        }
    }

@router.get('/note-edit/{id}')
async def notes(request: Request, id: int):
    note = await NoteDAO.find_one_or_none_by_id(data_id=id)
    categorys = await CategoryDAO.get_all()
    return templates.TemplateResponse(
        "note-edit.html",
        {
            "request": request,
            "note": note,
            "categorys": categorys
        }
    )

@router.post('/note-add')
async def note_add(data: Annotated[NoteAdd, Form()], id: Annotated[int | None, Query()] = None):
    if data.category_id == 0:
        data.category_id = None
    if id:
        await NoteDAO.update_by_id(id=id, **data.model_dump())
    else:
        await NoteDAO.add(**data.model_dump())
    return RedirectResponse("/notes", status_code=302)

@router.delete('/note-delete/{id}')
async def note_delete(query: Annotated[NoteDelete, Path()]):
    result = await NoteDAO.delete(id=query.id)
    return {'result': result}

# multiple body / single / json
@router.post('/note-pin/')
async def note_pin(id: Annotated[int, Body()], unpin: Annotated[bool, Body()]):
    #await NoteDAO.update(id=id, pinned=(not unpin))
    await NoteDAO.update_by_id(id=id, pinned=(not unpin))
    return {'id': id, 'unpin': unpin}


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
