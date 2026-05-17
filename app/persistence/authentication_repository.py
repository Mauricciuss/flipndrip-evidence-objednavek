from hmac import compare_digest

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.business.interfaces import AuthenticationRepositoryInterface
from app.persistence.models import UserModel


class AuthenticationRepository(AuthenticationRepositoryInterface):
    def __init__(self, session: Session) -> None:
        self._session = session

    def credentials_match(self, username: str, password: str) -> bool:
        """Compare credentials with stored users."""
        user = self._session.scalar(
            select(UserModel).where(UserModel.username == username),
        )
        if user is None or user.password is None:
            return False
        return compare_digest(user.password, password)
