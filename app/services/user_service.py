from app.core.database import get_connection
from app.core.security import hash_password
from app.models.user import User, UserCreate
from app.models.user import User
from app.models.enums import UserRole


def create_user(user_data: UserCreate) -> User:
    """Создаёт нового пользователя в базе данных."""

    login = user_data.login.strip()
    last_name = user_data.last_name.strip()
    first_name = user_data.first_name.strip()
    middle_name = user_data.middle_name.strip() if user_data.middle_name else None
    department_name = user_data.department.strip()

    if not login or not last_name or not first_name or not department_name:
        raise ValueError("Обязательные поля не могут быть пустыми.")

    connection = get_connection()
    cursor = connection.cursor()

    try:
        # Проверяем, занят ли логин
        cursor.execute("SELECT id FROM Users WHERE login = ?", (login,))

        if cursor.fetchone():
            raise ValueError("Пользователь с таким логином уже существует.")

        # Получаем ID роли
        cursor.execute("SELECT id FROM Roles WHERE name = ?", (user_data.role.value,))
        role = cursor.fetchone()

        if not role:
            raise ValueError("Указанная роль не найдена.")

        # Получаем ID подразделения
        cursor.execute("SELECT id FROM Departments WHERE name = ?", (department_name,))
        department = cursor.fetchone()

        if not department:
            raise ValueError("Указанное подразделение не найдено.")

        # Генерируем следующий ID пользователя
        cursor.execute("""
            SELECT ISNULL(
                MAX(TRY_CONVERT(INT, SUBSTRING(id, 4, LEN(id)))),
                0
            )
            FROM Users WITH (UPDLOCK, HOLDLOCK)
            WHERE id LIKE 'USR%'
        """)

        last_id = cursor.fetchone()[0]
        user_id = f"USR{last_id + 1:03d}"

        # Хешируем пароль
        password_hashed = hash_password(user_data.password)

        # Сохраняем пользователя
        cursor.execute(
            """
            INSERT INTO Users (
                id,
                login,
                password_hash,
                last_name,
                first_name,
                middle_name,
                role_id,
                department_id
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
            (
                user_id,
                login,
                password_hashed,
                last_name,
                first_name,
                middle_name,
                role[0],
                department[0],
            ),
        )

        connection.commit()

        return User(
            id=user_id,
            login=login,
            last_name=last_name,
            first_name=first_name,
            middle_name=middle_name,
            role=user_data.role,
            department=department_name,
        )

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def get_departments() -> list[str]:
    """Возвращает список подразделений из базы данных."""

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT name
            FROM Departments
            ORDER BY name
        """)

        return [row[0] for row in cursor.fetchall()]

    finally:
        cursor.close()
        connection.close()


def get_users() -> list[User]:
    """Возвращает список всех пользователей системы."""

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT
                Users.id,
                Users.login,
                Users.last_name,
                Users.first_name,
                Users.middle_name,
                Roles.name,
                Departments.name
            FROM Users
            INNER JOIN Roles ON Users.role_id = Roles.id
            INNER JOIN Departments ON Users.department_id = Departments.id
            ORDER BY Users.last_name, Users.first_name
        """)

        rows = cursor.fetchall()

        return [
            User(
                id=row[0],
                login=row[1],
                last_name=row[2],
                first_name=row[3],
                middle_name=row[4],
                role=UserRole(row[5]),
                department=row[6],
            )
            for row in rows
        ]

    finally:
        cursor.close()
        connection.close()
