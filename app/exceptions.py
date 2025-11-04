from fastapi import HTTPException, status

TokenNoFound = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Токен истек не найден')