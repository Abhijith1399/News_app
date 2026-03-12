from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.infrastructure.database.sqlite import SessionLocal
from app.infrastructure.database.user_repo_impl import UserRepositoryImpl


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    repo = UserRepositoryImpl(db)
    try:
        return GetCurrentUser(repo).execute(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")
