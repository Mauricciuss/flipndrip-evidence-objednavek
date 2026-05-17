from decimal import Decimal

from sqlalchemy import ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.persistence.database import Base


class AddressModel(Base):
    __tablename__ = "Adresa"

    id: Mapped[int] = mapped_column("id_Adresa", primary_key=True)
    street: Mapped[str | None] = mapped_column("ulice", String)
    city: Mapped[str | None] = mapped_column("mesto", String)
    postal_code: Mapped[str | None] = mapped_column("PSC", String)


class CustomerModel(Base):
    __tablename__ = "Zakaznik"

    id: Mapped[int] = mapped_column("id_Zakaznik", primary_key=True)
    first_name: Mapped[str | None] = mapped_column("jmeno", String)
    last_name: Mapped[str | None] = mapped_column("prijmeni", String)
    email: Mapped[str | None] = mapped_column(String)
    phone: Mapped[str | None] = mapped_column("telefon", String)
    billing_address_id: Mapped[int | None] = mapped_column(
        "fakturacniAdresa",
        ForeignKey("Adresa.id_Adresa"),
    )


class OrderStatusModel(Base):
    __tablename__ = "StavObjednavky"

    id: Mapped[int] = mapped_column("id_StavObjednavky", primary_key=True)
    value: Mapped[str | None] = mapped_column("stav", String)


class CurrencyModel(Base):
    __tablename__ = "Mena"

    id: Mapped[int] = mapped_column("id_Mena", primary_key=True)
    code: Mapped[str | None] = mapped_column("mena", String)


class PaymentModel(Base):
    __tablename__ = "Platba"

    id: Mapped[int] = mapped_column("id_Platba", primary_key=True)
    amount: Mapped[Decimal | None] = mapped_column("castka", Numeric(10, 2))
    currency_id: Mapped[int | None] = mapped_column(
        "mena",
        ForeignKey("Mena.id_Mena"),
    )
    paid_at: Mapped[str | None] = mapped_column("datum", String)

    currency: Mapped[CurrencyModel | None] = relationship()


class OrderModel(Base):
    __tablename__ = "Objednavka"

    id: Mapped[int] = mapped_column("id_Objednavka", primary_key=True, index=True)
    customer_id: Mapped[int | None] = mapped_column(
        "zakaznik",
        ForeignKey("Zakaznik.id_Zakaznik"),
    )
    created_at: Mapped[str | None] = mapped_column("datumVytvoreni", String)
    status_id: Mapped[int | None] = mapped_column(
        "stav",
        ForeignKey("StavObjednavky.id_StavObjednavky"),
    )
    total_price: Mapped[Decimal | None] = mapped_column(
        "celkovaCena",
        Numeric(10, 2),
    )
    delivery_address_id: Mapped[int | None] = mapped_column(
        "adresaDoruceni",
        ForeignKey("Adresa.id_Adresa"),
    )
    payment_id: Mapped[int | None] = mapped_column(
        "platba",
        ForeignKey("Platba.id_Platba"),
        unique=True,
    )

    customer: Mapped[CustomerModel | None] = relationship()
    delivery_address: Mapped[AddressModel | None] = relationship()
    status: Mapped[OrderStatusModel | None] = relationship()
    payment: Mapped[PaymentModel | None] = relationship()
    items: Mapped[list["OrderProductModel"]] = relationship(back_populates="order")


class CategoryModel(Base):
    __tablename__ = "Kategorie"

    id: Mapped[int] = mapped_column("id_Kategorie", primary_key=True)
    name: Mapped[str | None] = mapped_column("nazev", String)


class ManufacturerModel(Base):
    __tablename__ = "Vyrobce"

    id: Mapped[int] = mapped_column("id_Vyrobce", primary_key=True)
    name: Mapped[str | None] = mapped_column("nazev", String)


class ProductModel(Base):
    __tablename__ = "Produkt"

    id: Mapped[int] = mapped_column("id_Produkt", primary_key=True, index=True)
    name: Mapped[str | None] = mapped_column("nazev", String)
    category_id: Mapped[int | None] = mapped_column(
        "kategorie",
        ForeignKey("Kategorie.id_Kategorie"),
    )
    manufacturer_id: Mapped[int | None] = mapped_column(
        "vyrobce",
        ForeignKey("Vyrobce.id_Vyrobce"),
    )
    size: Mapped[str | None] = mapped_column("velikost", String)
    price: Mapped[Decimal | None] = mapped_column("cena", Numeric(10, 2))

    category: Mapped[CategoryModel | None] = relationship()
    manufacturer: Mapped[ManufacturerModel | None] = relationship()


class OrderProductModel(Base):
    __tablename__ = "Objednavka_Produkt"

    order_id: Mapped[int] = mapped_column(
        "id_Objednavka",
        ForeignKey("Objednavka.id_Objednavka"),
        primary_key=True,
    )
    product_id: Mapped[int] = mapped_column(
        "id_Produkt",
        ForeignKey("Produkt.id_Produkt"),
        primary_key=True,
    )
    quantity: Mapped[int | None] = mapped_column("mnozstvi", Integer, default=1)
    unit_price: Mapped[Decimal | None] = mapped_column("cenaZaKus", Numeric(10, 2))

    order: Mapped[OrderModel] = relationship(back_populates="items")
    product: Mapped[ProductModel] = relationship()


class WarehouseModel(Base):
    __tablename__ = "Sklad"

    id: Mapped[int] = mapped_column("id_Sklad", primary_key=True)
    name: Mapped[str | None] = mapped_column("nazev", String)
    address_id: Mapped[int | None] = mapped_column("adresa", Integer)
    manager_id: Mapped[int | None] = mapped_column("spravce", Integer)


class UserModel(Base):
    __tablename__ = "Uzivatel"

    id: Mapped[int] = mapped_column("id_Uzivatel", primary_key=True)
    username: Mapped[str | None] = mapped_column(String, unique=True)
    password: Mapped[str | None] = mapped_column(String)
    role_id: Mapped[int | None] = mapped_column("role", Integer)


class RestockModel(Base):
    __tablename__ = "Naskladneni"

    id: Mapped[int] = mapped_column("id_Naskladneni", primary_key=True)
    warehouse_id: Mapped[int | None] = mapped_column(
        "sklad",
        ForeignKey("Sklad.id_Sklad"),
    )
    product_id: Mapped[int | None] = mapped_column(
        "produkt",
        ForeignKey("Produkt.id_Produkt"),
    )
    stocked_at: Mapped[str | None] = mapped_column("datumNaskladneni", String)
    quantity: Mapped[int | None] = mapped_column("mnozstvi", Integer)
    purchase_price: Mapped[Decimal | None] = mapped_column(
        "nakupniCena",
        Numeric(10, 2),
    )

    warehouse: Mapped[WarehouseModel | None] = relationship()
    product: Mapped[ProductModel | None] = relationship()
