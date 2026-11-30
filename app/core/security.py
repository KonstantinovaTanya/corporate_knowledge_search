from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

def hash_password(password: str) -> str:
    """Создает хэш пароль"""

    return password_hash.hash(password)

def verify_password(password: str, hashed_password: str) -> bool:
    """Проверяет пароль"""

    return password_hash.verify(password, hashed_password)