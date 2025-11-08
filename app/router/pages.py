import random
from typing import Annotated

from fastapi import APIRouter, Request, Body, Form, Query, Path, Depends
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from app.auth.dependencies import get_current_user
from app.dao.dao import NoteDAO, CategoryDAO
from app.models import User, Note
from app.validation import NoteAdd, NoteDelete

router = APIRouter(
    tags=['Notes'],
    responses={404: {"description": "Not found"}},
)

templates = Jinja2Templates(directory='app/templates')


@router.get('/notes/')
async def notes(
        request: Request,
        category_id: int | None = None,
        user: User = Depends(get_current_user)
):
    notes = await NoteDAO.get_all(
        category_id=category_id,
    )
    categorys = await CategoryDAO.get_all()
    return templates.TemplateResponse(
        "notes.html",
        {
            "request": request,
            "note": {},
            "user": user,
            "notes": notes,
            "categorys": categorys
        }
    )

@router.get('/note-edit/{id}')
async def note_edit(request: Request, id: int):
    note = await NoteDAO.find_one_or_none_by_id(data_id=id)
    categorys = await CategoryDAO.get_all()
    return templates.TemplateResponse(
        "note-edit.html",
        {
            "request": request,
            "note": note,
            "image": Note.find_note_image(id),
            "categorys": categorys
        }
    )

@router.post('/note-add')
async def note_add(
        data: Annotated[NoteAdd, Form()],
        id: Annotated[int | None, Query()] = None,
):
    if data.delete_image and id:
        Note.remove_note_image(id)
    if data.category_id == 0:
        data.category_id = None
    image = data.image
    del(data.image, data.delete_image)
    if id:
        await NoteDAO.update_by_id(id=id, values=data)
    else:
        values = data.model_dump()
        id = await NoteDAO.add(**values)
    Note.save_note_image(image, id)
    return RedirectResponse("/notes", status_code=302)

@router.delete('/note-delete/{id}')
async def note_delete(query: Annotated[NoteDelete, Path()]):
    result = await NoteDAO.delete(id=query.id)
    return {'result': result}

@router.post('/note-pin/')
async def note_pin(id: Annotated[int, Body()], unpin: Annotated[bool, Body()]):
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

@router.get("/profile/")
async def profile_page(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse(
        "auth/profile.html",
        {
            "request": request,
            "user": user,
            "random": random.randint(1000, 9999),
        }
    )
