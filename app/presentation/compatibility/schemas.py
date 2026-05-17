from pydantic import BaseModel


class LoginRequest(BaseModel):
    username: str
    password: str


class LoginResponse(BaseModel):
    success: bool
    message: str


class AddProductRequest(BaseModel):
    nazev: str
    velikost: str | None = None
    cena: int
    skladem: int


class RestockRequest(BaseModel):
    product_id: int
    quantity: int


class ApiResponse(BaseModel):
    success: bool
    message: str
