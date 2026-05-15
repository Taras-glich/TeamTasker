from sqlalchemy import select

from app.models.user import User
from app.repositories.base import BaseRepository
from app.schemas.user import UserCreate


class UserRepository(BaseRepository):
    def list_all(self) -> list[User]:
        statement = select(User).order_by(User.id)
        return list(self.session.scalars(statement))

    def get_by_email(self, email: str) -> User | None:
        statement = select(User).where(User.email == email)
        return self.session.scalar(statement)

    def create(self, payload: UserCreate) -> User:
        user = User(email=payload.email, full_name=payload.full_name)
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        return user

