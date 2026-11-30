from fastapi import APIRouter, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from fastapi import Depends

from app.services.auth_service import authenticate_user
from app.core.auth import create_access_token

router = APIRouter(prefix="/auth", tags=["Авторизация"])


@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    """Выполняет вход пользователя в систему."""

    user_id = authenticate_user(form_data.username, form_data.password)

    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверный логин или пароль",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token({"sub": user_id})

    return {
        "message": "Вы успешно вошли в систему!",
        "access_token": access_token,
        "token_type": "bearer",
    }
