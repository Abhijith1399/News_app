from app.domain.entities.user import User
from app.infrastructure.security.password_hash import hash_password

class RegisterUser:
    def __init__(self, repo):
        self.repo = repo

    def execute(self, username, email, password):
        # Check if user already exists
        if self.repo.get_by_email(email):
            raise ValueError("User already exists")

        # Hash the password safely
        hashed_pwd = hash_password(password)

        # Create user entity
        user = User(
            username=username,
            email=email,
            password=hashed_pwd
        )

        # Save user to database
        return self.repo.create_user(user)
