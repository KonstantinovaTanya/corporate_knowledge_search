from fastapi import APIRouter, HTTPException, Depends, Form

from app.models.user import User, UserCreate
from app.models.enums import UserRole
from app.services.user_service import create_user, get_departments
from app.core.auth import get_current_admin
from app.services.user_service import create_user, get_departments, get_users

router = APIRouter(prefix="/users", tags=["Пользователи"])


@router.post("/", status_code=201)
def register_user(
    login: str = Form(..., min_length=3, max_length=100),
    password: str = Form(..., min_length=8),
    last_name: str = Form(..., min_length=1, max_length=100),
    first_name: str = Form(..., min_length=1, max_length=100),
    middle_name: str | None = Form(None, max_length=100),
    role: UserRole = Form(...),
    department: str = Form(...),
    current_admin: User = Depends(get_current_admin),
):
    """Создаёт нового пользователя."""

    try:
        user_data = UserCreate(
            login=login,
            password=password,
            last_name=last_name,
            first_name=first_name,
            middle_name=middle_name,
            role=role,
            department=department,
        )

        user = create_user(user_data)

        return {"message": "Пользователь успешно создан!", "user": user}

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        raise HTTPException(status_code=500, detail="Не удалось создать пользователя.")


@router.get("/departments")
def list_departments(current_admin: User = Depends(get_current_admin)):
    """Возвращает список подразделений."""

    try:
        return {"departments": get_departments()}

    except Exception:
        raise HTTPException(
            status_code=500, detail="Не удалось получить список подразделений."
        )


@router.get("/", response_model=list[User])
def list_users(current_admin: User = Depends(get_current_admin)):
    """Возвращает список всех пользователей системы."""

    try:
        return get_users()
    except Exception:
        raise HTTPException(
            status_code=500, detail="Не удалось получить список пользователей."
        )
