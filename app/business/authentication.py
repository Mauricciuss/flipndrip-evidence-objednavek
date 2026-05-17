from dataclasses import dataclass


@dataclass(frozen=True)
class AuthenticationResult:
    success: bool
    message: str
