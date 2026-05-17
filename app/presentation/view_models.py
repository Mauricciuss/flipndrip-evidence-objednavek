"""Localized models shared by HTML templates and the compatibility API."""

from pydantic import BaseModel

from app.business.inventory import StockItem, Warehouse
from app.business.order import Order


class ProductView(BaseModel):
    id: int
    nazev: str
    velikost: str
    cena: int
    skladem: int

    @classmethod
    def from_business(cls, item: StockItem) -> "ProductView":
        return cls(
            id=item.id,
            nazev=item.name,
            velikost=item.size or "",
            cena=int(item.price),
            skladem=item.stocked_quantity,
        )


class WarehouseView(BaseModel):
    id: int
    nazev: str

    @classmethod
    def from_business(cls, warehouse: Warehouse) -> "WarehouseView":
        return cls(id=warehouse.id, nazev=warehouse.name)


class WarehouseStockGroupView(BaseModel):
    id: int
    nazev: str
    produkty: list[ProductView]


class OrderView(BaseModel):
    id: int
    cas_prijeti: str
    adresa: str
    zpusob_platby: str

    @classmethod
    def from_business(cls, order: Order) -> "OrderView":
        return cls(
            id=order.id,
            cas_prijeti=order.created_at.strftime("%d.%m. %H:%M"),
            adresa=order.delivery_address or "",
            zpusob_platby=_payment_label(order),
        )


class OrderDetailView(BaseModel):
    id: int
    stav: str
    cas_prijeti: str
    adresa: str
    celkova_cena: int
    platba: str

    @classmethod
    def from_business(cls, order: Order) -> "OrderDetailView":
        return cls(
            id=order.id,
            stav=order.status.value,
            cas_prijeti=order.created_at.strftime("%d.%m.%Y %H:%M"),
            adresa=order.delivery_address or "",
            celkova_cena=int(order.total_price),
            platba=_payment_label(order),
        )


def _payment_label(order: Order) -> str:
    # Present stored payment data, not a placeholder.
    if order.payment_amount is None:
        return "Neuhrazeno"
    amount = f"{order.payment_amount:f}".rstrip("0").rstrip(".")
    return " ".join(
        part
        for part in (amount, order.payment_currency or "")
        if part
    )
