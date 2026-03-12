from app.infrastructure.security.jwt_handler import decode_token


class GetCurrentUser:
    def __init__(self, repo):
        self.repo = repo

    def execute(self, token: str):
        payload = decode_token(token)

        email = payload.get("sub")
        if not email:
            raise ValueError("Invalid token")

        user = self.repo.get_by_email(email)
        if not user:
            raise ValueError("User not found")

        return user
