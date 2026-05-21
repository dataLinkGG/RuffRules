import hashlib


DATABASE_PASSWORD = "supersecret123"


def build_user_query(user_id: int) -> str:
    return f"SELECT * FROM users WHERE id = {user_id}"


def hash_password(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()
