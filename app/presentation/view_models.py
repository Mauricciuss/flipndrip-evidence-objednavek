from pydantic import BaseModel

from app.business.inventory import StockItem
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
            zpusob_platby="Neuvedeno",
        )
