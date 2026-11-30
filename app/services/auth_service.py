from app.core.database import get_connection
from app.core.security import hash_password, verify_password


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


def change_password(user_id: str, current_password: str, new_password: str):
    """Изменяет пароль пользователя."""

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT password_hash
            FROM Users
            WHERE id = ?
        """,
            (user_id,),
        )

        user = cursor.fetchone()

        if not user:
            raise ValueError("Пользователь не найден.")

        if not verify_password(current_password, user[0]):
            raise ValueError("Неверно указан текущий пароль.")

        if current_password == new_password:
            raise ValueError("Новый пароль должен отличаться от текущего.")

        new_password_hash = hash_password(new_password)

        cursor.execute(
            """
            UPDATE Users
            SET password_hash = ?
            WHERE id = ?
        """,
            (new_password_hash, user_id),
        )

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()
