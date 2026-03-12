from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer
from app.schemas.auth_schema import RegisterSchema, LoginSchema, UserOut
from app.api.dependencies import get_db, get_current_user
from app.infrastructure.database.user_repo_impl import UserRepositoryImpl
from app.domain.usecases.register_user import RegisterUser
from app.domain.usecases.login_user import LoginUser
from app.domain.usecases.get_current_user import GetCurrentUser



# 👇 PUT THESE HERE
router = APIRouter(prefix="/auth", tags=["Auth"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

# Dependency — repo
def get_repo(db: Session = Depends(get_db)):
    return UserRepositoryImpl(db)


# Dependency — register service
def get_register_service(repo: UserRepositoryImpl = Depends(get_repo)):
    return RegisterUser(repo)


@router.post("/register")
async def register_user(
    data: RegisterSchema,
    register_service: RegisterUser = Depends(get_register_service)
):
    try:
        user = register_service.execute(
            data.username,
            data.email,
            data.password
        )

        return {
            "success": True,
            "message": "User registered successfully",
            "user": {
                "id": user.id,
                "username": user.username
            }
        }

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail={"success": False, "message": str(e)}
        )


@router.post("/login")
def login(data: LoginSchema, db: Session = Depends(get_db)):
    repo = UserRepositoryImpl(db)
    try:
        token = LoginUser(repo).execute(data.email, data.password)
        return {"access_token": token}
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
@router.get("/me", response_model=UserOut)
def get_me(
    token: str = Depends(oauth2_scheme),
    repo: UserRepositoryImpl = Depends(get_repo)
):
    service = GetCurrentUser(repo)
    return service.execute(token)
