import os
from typing import List

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from app.config import get_settings

settings = get_settings()
app = FastAPI(title=settings.app_name)

# BASE_DIR = /app/app
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FE_PATH = os.path.join(BASE_DIR, "fe")


app.mount("/static", StaticFiles(directory=os.path.join(FE_PATH, "static")), name="static")
templates = Jinja2Templates(directory=os.path.join(FE_PATH, "templates"))

# API rozhraní
class Product(BaseModel):
    nazev: str
    velikost: str
    cena: int
    skladem: int

class Order(BaseModel):
    id: int
    cas_prijeti: str
    adresa: str
    zpusob_platby: str

class LoginRequest(BaseModel):
    username: str
    password: str

class LoginResponse(BaseModel):
    success: bool
    message: str


def get_test_products() -> List[Product]:
    return [
        Product(nazev="FlipnDrip Hoodie Black", velikost="L", cena=1290, skladem=5),
        Product(nazev="FlipnDrip Tee White", velikost="M", cena=590, skladem=12),
    ]


def get_test_orders() -> List[Order]:
    return [
        Order(id=1001, cas_prijeti="12.05. 14:20", adresa="Praha 1", zpusob_platby="Dobírka"),
        Order(id=1002, cas_prijeti="12.05. 15:10", adresa="Brno", zpusob_platby="Karta online"),
    ]


@app.get("/api/zbozi", response_model=List[Product])
async def api_zbozi():
    return get_test_products()


@app.get("/api/objednavky", response_model=List[Order])
async def api_objednavky():
    return get_test_orders()


@app.post("/api/login", response_model=LoginResponse)
async def api_login(payload: LoginRequest):
    #pridat autentizaci
    if payload.username == "admin" and payload.password == "password":
        return LoginResponse(success=True, message="Přihlášení úspěšné")
    return LoginResponse(success=False, message="Neplatné přihlašovací údaje")

#endpointy

@app.get("/", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse(
        request=request, 
        name="index.html", 
        context={"error": None}
    )

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard_page(request: Request):
    return templates.TemplateResponse(
        request=request, 
        name="dashboard.html"
    )

@app.get("/zbozi", response_class=HTMLResponse)
async def zbozi_page(request: Request):
    testovaci_produkty = [
        {"nazev": "FlipnDrip Hoodie Black", "velikost": "L", "cena": 1290, "skladem": 5},
        {"nazev": "FlipnDrip Tee White", "velikost": "M", "cena": 590, "skladem": 12}
    ]
    return templates.TemplateResponse(
        request=request, 
        name="zbozi.html", 
        context={"produkty": testovaci_produkty}
    )

@app.get("/objednavky", response_class=HTMLResponse)
async def objednavky_page(request: Request):
    testovaci_objednavky = [
        {"id": 1001, "cas_prijeti": "12.05. 14:20", "adresa": "Praha 1", "zpusob_platby": "Dobírka"},
        {"id": 1002, "cas_prijeti": "12.05. 15:10", "adresa": "Brno", "zpusob_platby": "Karta online"}
    ]
    return templates.TemplateResponse(
        request=request, 
        name="objednavky.html", 
        context={"objednavky": testovaci_objednavky}
    )

@app.get("/logout")
async def logout():
    from fastapi.responses import RedirectResponse
    return RedirectResponse(url="/")