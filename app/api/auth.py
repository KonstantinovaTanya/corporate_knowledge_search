from fastapi import APIRouter, HTTPException, status, Depends, Form
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel, Field

from app.services.auth_service import authenticate_user, change_password
from app.core.auth import create_access_token, get_current_user
from app.models.user import User

router = APIRouter(prefix="/auth", tags=["Авторизация"])


class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str = Field(min_length=8)
    confirm_password: str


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


@router.post("/change-password")
def update_password(
    current_password: str = Form(...),
    new_password: str = Form(..., min_length=8),
    confirm_password: str = Form(...),
    current_user: User = Depends(get_current_user),
):
    """Изменяет пароль текущего пользователя."""

    if new_password != confirm_password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Новый пароль и подтверждение не совпадают.",
        )

    try:
        change_password(current_user.id, current_password, new_password)

        return {"message": "Пароль успешно изменён!"}

    except ValueError as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))
