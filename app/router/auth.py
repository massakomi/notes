from typing import List

from fastapi import APIRouter, Response, Depends, HTTPException
from starlette import status

from app.auth.auth import authenticate_user, create_access_token
from app.auth.dependencies import get_current_user
from app.auth.schemas import SUserRegister, SUserAuth, EmailModel, SUserAddDB, SUserInfo, SUserProfile
from app.dao.dao import UsersDAO
from app.models import User

router = APIRouter(prefix='/auth', tags=['Auth'])

@router.post("/profile-edit/")
async def profile_edit(user_data: SUserProfile) -> dict:
    user = await UsersDAO.find_one_or_none(filters=EmailModel(email=user_data.email))
    if not user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Пользователь не существует')
    if not user_data.password:
        del user_data.password
    del user_data.confirm_password
    await UsersDAO.update_by_id(id=user.id, values=user_data)
    return {'message': f'Профиль обновлен!'}

@router.post("/register/")
async def register_user(user_data: SUserRegister) -> dict:
    user = await UsersDAO.find_one_or_none(filters=EmailModel(email=user_data.email))
    if user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Пользователь уже существует')
    user_data_dict = user_data.model_dump()
    del user_data_dict['confirm_password']
    await UsersDAO.add_values(values=SUserAddDB(**user_data_dict))
    return {'message': f'Вы успешно зарегистрированы!'}


@router.post("/login/")
async def auth_user(response: Response, user_data: SUserAuth):
    check = await authenticate_user(email=user_data.email, password=user_data.password)
    if check is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Неверная почта или пароль')
    access_token = create_access_token({"sub": str(check.id)})
    response.set_cookie(key="users_access_token", value=access_token, httponly=False)
    return {'ok': True, 'access_token': access_token, 'message': 'Авторизация успешна!'}


@router.post("/logout/")
async def logout_user(response: Response):
    response.delete_cookie(key="users_access_token")
    return {'message': 'Пользователь успешно вышел из системы'}


@router.get("/me/")
async def get_me(user_data: User = Depends(get_current_user)) -> SUserInfo:
    return SUserInfo.model_validate(user_data)


@router.delete("/user/{id}")
async def deleteById(id: int):
    # logger.info(f"Удаление....")
    return await UsersDAO.delete(filters=EmailModel(email="user@example.com"))


@router.get("/all_users/")
# + проверка на админа убрал ,user_data: User = Depends(get_current_admin_user)
async def get_all_users() -> List[SUserInfo]:
    return await UsersDAO.find_all(filters=None)