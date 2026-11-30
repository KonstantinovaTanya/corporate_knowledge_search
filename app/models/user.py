from pydantic import BaseModel, Field, field_validator

from app.models.enums import UserRole


class User(BaseModel):
    """Модель пользователя системы."""

    id: str
    login: str
    last_name: str
    first_name: str
    middle_name: str | None = None
    role: UserRole
    department: str


class UserCreate(BaseModel):
    """Данные для создания нового пользователя."""

    login: str = Field(min_length=3, max_length=100)
    password: str
    last_name: str = Field(max_length=100)
    first_name: str = Field(max_length=100)
    middle_name: str | None = Field(default=None, max_length=100)
    role: UserRole
    department: str

    @field_validator("password")
    @classmethod
    def validate_password(cls, value):
        if len(value) < 8:
            raise ValueError("Пароль должен содержать не менее 8 символов.")
        return value

    @field_validator("login", "last_name", "first_name", "department")
    @classmethod
    def validate_required_fields(cls, value):
        if not value.strip():
            raise ValueError("Поле не может быть пустым.")
        return value.strip()


class UserLogin(BaseModel):
    """Данные для входа в систему."""

    login: str
    password: str
