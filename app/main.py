from contextlib import asynccontextmanager
from pathlib import Path
from urllib.parse import parse_qs

from fastapi import Depends, FastAPI, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse, Response
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from app.business.interfaces import (
    InventoryServiceInterface,
    OrderServiceInterface,
)
from app.business.inventory import StockItem
from app.business.order import Order as BusinessOrder
from app.config import get_settings
from app.persistence.database import create_database
from app.presentation.dependencies import (
    get_inventory_service,
    get_order_service,
)
from app.presentation.health import router as health_router
from app.presentation.orders import router as orders_router
from app.presentation.stock import router as stock_router

settings = get_settings()
BASE_DIR = Path(__file__).resolve().parent
FE_PATH = BASE_DIR / "fe"

"""# BASE_DIR = /app/app
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FE_PATH = os.path.join(BASE_DIR, "fe")"""

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_database()
    yield


app = FastAPI(title=settings.app_name, lifespan=lifespan)
app.mount(
    "/static",
    StaticFiles(directory=FE_PATH / "static"),
    name="static",
)
templates = Jinja2Templates(directory=FE_PATH / "templates")

app.include_router(health_router)
app.include_router(orders_router)
app.include_router(stock_router)


class Product(BaseModel):
    id: int #pridan identifikator pro naslednou praci s produktem - pridani...
    nazev: str
    velikost: str
    cena: int
    skladem: int
    sklad_nazev: str | None = None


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


class AddProductRequest(BaseModel): #POST /api/zbozi
    nazev: str
    velikost: str | None = None #kdyby nahodou produkt nemel velist
    cena: int
    skladem: int


class RestockRequest(BaseModel): #POST /api/zbozi/restock
    product_id: int
    quantity: int


class ApiResponse(BaseModel):
    success: bool
    message: str #"Produkt byl přidán" "Neplatné parametry"


def _product_from_stock_item(item: StockItem) -> Product:
    return Product(
        id=item.id, #class produkt ma nove id
        nazev=item.name,
        velikost=item.size or "",
        cena=int(item.price),
        skladem=item.stocked_quantity,
        sklad_nazev=getattr(item, "warehouse_name", None) or "Neznámý sklad",
    )


def _order_from_business(order: BusinessOrder) -> Order:
    return Order(
        id=order.id,
        cas_prijeti=order.created_at.strftime("%d.%m. %H:%M"),
        adresa=order.delivery_address or "",
        zpusob_platby="Neuvedeno",
    )


def _login_response(username: str, password: str) -> LoginResponse:
    if username == "admin" and password == "password":
        return LoginResponse(success=True, message="Přihlášení úspěšné")
    return LoginResponse(success=False, message="Neplatné přihlašovací údaje")


@app.get("/api/zbozi", response_model=list[Product])
def api_zbozi(
    service: InventoryServiceInterface = Depends(get_inventory_service),
) -> list[Product]:
    return [
        _product_from_stock_item(item)
        for item in service.list_stock_items()
    ]


@app.get("/api/objednavky", response_model=list[Order])
def api_objednavky(
    service: OrderServiceInterface = Depends(get_order_service),
) -> list[Order]:
    return [
        _order_from_business(order)
        for order in service.list_orders()
    ]


@app.get("/api/objednavky/{order_id}", response_model=Order)
def api_objednavka_detail(
    order_id: int,
    service: OrderServiceInterface = Depends(get_order_service),
) -> Order:
    order = service.get_order(order_id)
    if order is None:
        raise ValueError(f"Objednávka {order_id} nebyla nalezena.")
    return _order_from_business(order)


@app.post("/api/login", response_model=LoginResponse)
async def api_login(payload: LoginRequest) -> LoginResponse:
    return _login_response(payload.username, payload.password)


@app.post("/api/zbozi", response_model=ApiResponse)
async def api_add_product(payload: AddProductRequest) -> ApiResponse:
    if not payload.nazev or payload.cena < 0 or payload.skladem < 0:
        return ApiResponse(success=False, message="Neplatné parametry")
    # TODO: vlozeni produktu do databaze
    return ApiResponse(success=True, message="Produkt byl přidán")


@app.post("/api/zbozi/restock", response_model=ApiResponse)
async def api_restock_product(payload: RestockRequest) -> ApiResponse:
    if payload.product_id <= 0 or payload.quantity <= 0:
        return ApiResponse(success=False, message="Neplatné parametry")
    # TODO: naskladneni produktu v databazi
    return ApiResponse(success=True, message="Produkt byl naskladněn")


@app.get("/", response_class=HTMLResponse)
async def login_page(request: Request) -> Response:
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"error": None},
    )


@app.post("/login", response_class=HTMLResponse)
async def login_form(request: Request) -> Response:
    form = parse_qs((await request.body()).decode())
    response = _login_response(
        form.get("username", [""])[0],
        form.get("password", [""])[0],
    )
    if response.success:
        return RedirectResponse(
            url="/dashboard",
            status_code=status.HTTP_303_SEE_OTHER,
        )

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"error": response.message},
        status_code=status.HTTP_401_UNAUTHORIZED,
    )


@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard_page(request: Request) -> Response:
    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
    )

@app.get("/zbozi", response_class=HTMLResponse)
async def zbozi_page(
    request: Request,
    service: InventoryServiceInterface = Depends(get_inventory_service),
) -> Response:
    # nacteni dat z db, podminka osetri jestli existuji, pokud ne tak pouzuje demo
    db_produkty = [
        _product_from_stock_item(item)
        for item in service.list_stock_items()
    ]

    # demo data
    demo_produkty = [
        Product(
            id=1,
            nazev='Tričko "Kód je život" černé',
            velikost='L',
            cena=499,
            skladem=40,
            sklad_nazev='Centrální sklad Praha',
        ),
        Product(
            id=2,
            nazev='Tričko "Kód je život" bílé',
            velikost='M',
            cena=499,
            skladem=35,
            sklad_nazev='Centrální sklad Praha',
        ),
        Product(
            id=3,
            nazev='Mikina s logem "Binary"',
            velikost='XL',
            cena=1299,
            skladem=20,
            sklad_nazev='Centrální sklad Praha',
        ),
        Product(
            id=4,
            nazev='Plátěná taška "Eco-Dev"',
            velikost='Univerzální',
            cena=250,
            skladem=60,
            sklad_nazev='Regionální sklad Brno',
        ),
        Product(
            id=5,
            nazev='Tričko "I Love SQL"',
            velikost='S',
            cena=450,
            skladem=30,
            sklad_nazev='Regionální sklad Brno',
        ),
    ]

    #podminka na existenci produktu v db, jen pro muj test zobrazeni
    produkty = db_produkty if db_produkty else demo_produkty

    skupiny_skladu: dict[str, list[Product]] = {}
    for produkt in produkty:
        sklad_nazev = produkt.sklad_nazev or "Neznámý sklad"
        skupiny_skladu.setdefault(sklad_nazev, []).append(produkt)

    ulozene_sklady = [
        {"nazev": nazev, "produkty": skupina}
        for nazev, skupina in skupiny_skladu.items()
    ]

    return templates.TemplateResponse(
        request=request,
        name="zbozi.html",
        context={
            "sklady": ulozene_sklady,
        },
    )

@app.post("/zbozi/naskladnit", response_class=HTMLResponse)
async def zbozi_restock(
    request: Request,
    service: InventoryServiceInterface = Depends(get_inventory_service),
) -> Response:
    form = await request.form()
    product_id = form.get("product_id")
    quantity = form.get("quantity")
    
    try:
        p_id = int(product_id)
        qty = int(quantity)
    except (TypeError, ValueError):
        return RedirectResponse(url="/zbozi", status_code=status.HTTP_303_SEE_OTHER)

    try:
        service.restock_item(product_id=p_id, quantity=qty)
    except Exception as e:
        print(f"Chyba při naskladnění: {e}")

    return RedirectResponse(url="/zbozi", status_code=status.HTTP_303_SEE_OTHER)


@app.post("/zbozi/pridat", response_class=HTMLResponse)
async def zbozi_add(
    request: Request,
    service: InventoryServiceInterface = Depends(get_inventory_service),
) -> Response:
    form = await request.form()
    name = form.get("nazev", "").strip()
    size = form.get("velikost", "").strip()
    price = form.get("cena", "").strip()
    quantity = form.get("skladem", "").strip()
    sklad_nazev = form.get("sklad_nazev", "").strip() #info o skladu z modalu

    if not name:
        return RedirectResponse(url="/zbozi", status_code=status.HTTP_303_SEE_OTHER)

    try:
        int(price)
        int(quantity)
    except (TypeError, ValueError):
        return RedirectResponse(url="/zbozi", status_code=status.HTTP_303_SEE_OTHER)

    try:
        service.create_stock_item(
            name=name,
            size=size if size else None,
            price=float(price),
            stocked_quantity=int(quantity),
            warehouse_name=sklad_nazev if sklad_nazev else "Centrální sklad Praha"
        )
    except Exception as e:
        print(f"Chyba při přidávání produktu: {e}")

    return RedirectResponse(url="/zbozi", status_code=status.HTTP_303_SEE_OTHER)


@app.get("/objednavky", response_class=HTMLResponse)
async def objednavky_page(
    request: Request,
    service: OrderServiceInterface = Depends(get_order_service),
) -> Response:
    return templates.TemplateResponse(
        request=request,
        name="objednavky.html",
        context={
            "objednavky": [
                _order_from_business(order)
                for order in service.list_orders()
            ],
        },
    )


@app.get("/logout")
async def logout() -> RedirectResponse:
    return RedirectResponse(url="/")
