from dataclasses import dataclass


@dataclass(frozen=True)
class AuthenticationResult:
    success: bool
    message: str


def authenticate(username: str, password: str) -> AuthenticationResult:
    if username == "admin" and password == "password":
        return AuthenticationResult(success=True, message="Přihlášení úspěšné")
    return AuthenticationResult(success=False, message="Neplatné přihlašovací údaje")
