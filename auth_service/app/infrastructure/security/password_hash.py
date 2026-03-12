from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Safe hash
def hash_password(password: str) -> str:
    return pwd_context.hash(password[:72])  # truncate to 72 chars max for bcrypt

# Safe verify
def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain[:72], hashed)
