from app.core.database import get_connection
from app.core.security import verify_password


def authenticate_user(login: str, password: str):
    """Проверяет логин и пароль пользователя."""

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT
                Users.id,
                Users.password_hash
            FROM Users
            WHERE Users.login = ?
        """,
            (login,),
        )

        user = cursor.fetchone()

        if not user:
            return None

        user_id, password_hash = user

        if not verify_password(password, password_hash):
            return None

        return user_id

    finally:
        cursor.close()
        connection.close()
