from app.business.authentication import AuthenticationResult
from app.business.interfaces import AuthenticationServiceInterface
from app.data.interfaces import AuthenticationRepositoryInterface


class AuthenticationService(AuthenticationServiceInterface):
    def __init__(self, repository: AuthenticationRepositoryInterface) -> None:
        self._repository = repository

    def authenticate(self, username: str, password: str) -> AuthenticationResult:
        """Validate stored user credentials."""
        if self._repository.credentials_match(username.strip(), password):
            return AuthenticationResult(
                success=True,
                message="Přihlášení úspěšné",
            )
        return AuthenticationResult(
            success=False,
            message="Neplatné přihlašovací údaje",
        )
