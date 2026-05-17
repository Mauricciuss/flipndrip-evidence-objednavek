from collections.abc import Sequence
from datetime import date
from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.orm import Session, joinedload

from app.data.interfaces import InventoryRepositoryInterface, StockItemRecord
from app.persistence.models import ProductModel, RestockModel, WarehouseModel


class InventoryRepository(InventoryRepositoryInterface):
    def __init__(self, session: Session) -> None:
        self._session = session

    def list_stock_items(self) -> Sequence[StockItemRecord]:
        quantities = self._load_quantities_by_product()
        products = self._session.scalars(
            select(ProductModel)
            .options(
                joinedload(ProductModel.category),
                joinedload(ProductModel.manufacturer),
            )
            .order_by(ProductModel.id),
        ).all()

        return [
            self._to_record(product, quantities.get(product.id, 0))
            for product in products
        ]

    def get_stock_item(self, product_id: int) -> StockItemRecord | None:
        product = self._session.scalar(
            select(ProductModel)
            .options(
                joinedload(ProductModel.category),
                joinedload(ProductModel.manufacturer),
            )
            .where(ProductModel.id == product_id),
        )
        if product is None:
            return None

        return self._to_record(product, self._load_quantity(product_id))

    def create_stock_item(
        self,
        name: str,
        category_id: int | None,
        manufacturer_id: int | None,
        size: str | None,
        price: Decimal,
    ) -> StockItemRecord:
        product = ProductModel(
            name=name,
            category_id=category_id,
            manufacturer_id=manufacturer_id,
            size=size,
            price=price,
        )
        self._session.add(product)
        self._session.commit()
        self._session.refresh(product)

        created_item = self.get_stock_item(product.id)
        if created_item is None:
            raise RuntimeError("Created stock item could not be loaded")
        return created_item

    def restock_stock_item(
        self,
        product_id: int,
        quantity: int,
    ) -> StockItemRecord | None:
        product = self._session.get(ProductModel, product_id)
        if product is None:
            return None

        restock = RestockModel(
            warehouse_id=self._default_warehouse_id(),
            product_id=product_id,
            stocked_at=date.today().isoformat(),
            quantity=quantity,
            purchase_price=product.price or Decimal(0),
        )
        self._session.add(restock)
        self._session.commit()

        return self.get_stock_item(product_id)

    def _load_quantities_by_product(self) -> dict[int, int]:
        # Aggregate all restocks per product.
        rows = self._session.execute(
            select(
                RestockModel.product_id,
                func.coalesce(func.sum(RestockModel.quantity), 0),
            )
            .where(RestockModel.product_id.is_not(None))
            .group_by(RestockModel.product_id),
        ).all()

        return {product_id: int(quantity or 0) for product_id, quantity in rows}

    def _load_quantity(self, product_id: int) -> int:
        quantity = self._session.scalar(
            select(func.coalesce(func.sum(RestockModel.quantity), 0)).where(
                RestockModel.product_id == product_id,
            ),
        )
        return int(quantity or 0)

    def _default_warehouse_id(self) -> int:
        # Use the first configured warehouse for UI restocks.
        warehouse_id = self._session.scalar(
            select(WarehouseModel.id).order_by(WarehouseModel.id),
        )
        if warehouse_id is None:
            raise RuntimeError("No warehouse is configured")
        return warehouse_id

    @staticmethod
    def _to_record(product: ProductModel, quantity: int) -> StockItemRecord:
        return StockItemRecord(
            id=product.id,
            name=product.name or "",
            category=product.category.name if product.category else None,
            manufacturer=product.manufacturer.name if product.manufacturer else None,
            size=product.size,
            price=Decimal(product.price or 0),
            stocked_quantity=quantity,
        )
