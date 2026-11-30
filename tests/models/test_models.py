
import unittest
from pydantic import ValidationError

from app.models.user import User, UserCreate, UserLogin
from app.models.document import Document


class TestModels(unittest.TestCase):

    # Проверка создания пользователя
    def test_create_user(self):
        user = User(
            id="USR001",
            login="admin",
            last_name="Иванов",
            first_name="Иван",
            middle_name="Иванович",
            role="admin",
            department="Administrative"
        )

        self.assertEqual(user.role, "admin")
        self.assertEqual(user.login, "admin")

    # Проверка недопустимой роли
    def test_invalid_user_role(self):
        with self.assertRaises(ValidationError):
            User(
                id="USR002",
                login="employee",
                last_name="Петров",
                first_name="Пётр",
                role="manager",
                department="IT"
            )

    # Проверка создания данных для нового пользователя
    def test_create_user_data(self):
        user = UserCreate(
            login="employee1",
            password="Password123",
            last_name="Петров",
            first_name="Пётр",
            role="employee",
            department="IT"
        )

        self.assertEqual(user.login, "employee1")
        self.assertEqual(user.role, "employee")

    # Проверка минимальной длины пароля
    def test_invalid_user_password(self):
        with self.assertRaises(ValidationError):
            UserCreate(
                login="employee1",
                password="123",
                last_name="Петров",
                first_name="Пётр",
                role="employee",
                department="IT"
            )

    # Проверка данных для входа
    def test_create_user_login(self):
        user = UserLogin(
            login="admin",
            password="Password123"
        )

        self.assertEqual(user.login, "admin")

    # Проверка создания документа
    def test_create_document(self):
        document = Document(
            id="DOC101",
            title="Порядок предоставления административного доступа",
            department="IT",
            access_level="admin",
            author_id="USR001",
            content="Тестовое содержимое"
        )

        self.assertEqual(document.access_level, "admin")

    # Проверка недопустимого уровня доступа
    def test_invalid_access_level(self):
        with self.assertRaises(ValidationError):
            Document(
                id="DOC102",
                title="Тестовый документ",
                department="IT",
                access_level="private",
                author_id="USR002",
                content="Тест"
            )


if __name__ == "__main__":
    unittest.main()
