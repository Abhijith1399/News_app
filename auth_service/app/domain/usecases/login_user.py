from app.infrastructure.security.password_hash import verify_password
from app.infrastructure.security.jwt_handler import create_token

class LoginUser:
    def __init__(self, repo):
        self.repo = repo

    def execute(self, email, password):
        # Fetch user from repo
        user = self.repo.get_by_email(email)

        # Validate credentials
        if not user or not verify_password(password, user.password):
            raise ValueError("Invalid credentials")

        # Create JWT token
        token = create_token({
            "sub": user.email,
            "role": user.role
        })

        return token
