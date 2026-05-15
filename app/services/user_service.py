from sqlalchemy.orm import Session

from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate


class UserService:
    def __init__(self, session: Session) -> None:
        self.repository = UserRepository(session)

    def create_user(self, payload: UserCreate):
        return self.repository.create(payload)

    def list_users(self):
        return self.repository.list_all()

