from datetime import datetime, timedelta, timezone

from jose import JWTError, jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

from app.core.config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES
from app.core.database import get_connection
from app.models.user import User

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login", auto_error=False)


def create_access_token(data: dict) -> str:
    """Создаёт JWT-токен для пользователя."""

    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def decode_access_token(token: str) -> dict | None:
    """Проверяет токен и возвращает его данные."""

    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

    except JWTError:
        return None


def get_current_user(token: str = Depends(oauth2_scheme)) -> User:
    """Получает текущего пользователя по JWT-токену."""

    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Необходимо авторизоваться.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Не удалось проверить авторизацию",
        headers={"WWW-Authenticate": "Bearer"},
    )

    payload = decode_access_token(token)

    if payload is None:
        raise credentials_exception

    user_id = payload.get("sub")

    if not user_id:
        raise credentials_exception

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT
                Users.id,
                Users.login,
                Users.last_name,
                Users.first_name,
                Users.middle_name,
                Roles.name,
                Departments.name
            FROM Users
            JOIN Roles ON Users.role_id = Roles.id
            JOIN Departments ON Users.department_id = Departments.id
            WHERE Users.id = ?
        """,
            (user_id,),
        )

        row = cursor.fetchone()

        if not row:
            raise credentials_exception

        return User(
            id=row[0],
            login=row[1],
            last_name=row[2],
            first_name=row[3],
            middle_name=row[4],
            role=row[5],
            department=row[6],
        )

    finally:
        cursor.close()
        connection.close()


def get_current_admin(current_user: User = Depends(get_current_user)) -> User:
    """Проверяет, является ли пользователь администратором."""

    if current_user.role.value != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Недостаточно прав для выполнения операции",
        )

    return current_user
