from getpass import getpass

from app.core.database import get_connection
from app.core.security import hash_password

def create_admin():
    """Создает первого администратора системы"""

    login = input("Введите логин администратора: ").strip();
    password = getpass("Введите пароль: ")
    password_confirm = getpass("Повторите пароль: ")

    if not login or not password:
        print("Логин и пароль не могут буть пустыми.")
        return

    if password != password_confirm:
        print("Пароли не совподают.")
        return

    password_hashed = hash_password(password)

    connection = get_connection()
    cursor = connection.cursor()

    # Проверяем, существует ли такой логин
    cursor.execute(
        "SELECT id FROM Users WHERE login = ?",
        (login,)
    )

    if cursor.fetchone():
        print("Пользователь с таким логином уже существует.")
        cursor.close()
        connection.close()
        return

    # Получаем ID роли администратора
    cursor.execute(
        "SELECT id FROM Roles WHERE name = 'admin'"
    )
    role = cursor.fetchone()

    # Получаем ID подразделения Sysadmins
    cursor.execute(
        "SELECT id FROM Departments WHERE name = 'Sysadmins'"
    )
    department = cursor.fetchone()

    if not role or not department:
        print("Не удалось найти роль или подразделение.")
        cursor.close()
        connection.close()
        return

    # Создаём администратора
    cursor.execute("""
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
    """, (
        "USR001",
        login,
        password_hashed,
        "Системный",
        "Администратор",
        None,
        role[0],
        department[0]
    ))

    connection.commit()

    cursor.close()
    connection.close()

    print("Администратор успешно создан!")


if __name__ == "__main__":
    create_admin()
