import bcrypt
import jwt

SECRET_KEY = "my-secret-key"
ALGORITHM = "HS256"


# Hash password
def hash_password(password: str) -> str:
    hashed = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )

    return hashed.decode("utf-8")


# Kiểm tra password
def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:

    return bcrypt.checkpw(
        plain_password.encode("utf-8"),
        hashed_password.encode("utf-8")
    )


password = "Rikkei@123"
hashed_password = hash_password(password)

print("Hash:", hashed_password)

print(verify_password("Rikkei@123", hashed_password))
print(verify_password("Rikkei@456",hashed_password))