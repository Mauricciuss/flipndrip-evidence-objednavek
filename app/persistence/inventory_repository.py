from collections.abc import Sequence
from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.orm import Session, joinedload

from app.business.interfaces import InventoryRepositoryInterface
from app.business.inventory import StockItem, StockItemDraft
from app.persistence.models import ProductModel, RestockModel


class SqlAlchemyInventoryRepository(InventoryRepositoryInterface):
    def __init__(self, session: Session) -> None:
        self._session = session

    def list_stock_items(self) -> Sequence[StockItem]:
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
            self._to_business(product, quantities.get(product.id, 0))
            for product in products
        ]

    def get_stock_item(self, product_id: int) -> StockItem | None:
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

        return self._to_business(product, self._load_quantity(product_id))

    def create_stock_item(self, item: StockItemDraft) -> StockItem:
        product = ProductModel(
            name=item.name,
            category_id=item.category_id,
            manufacturer_id=item.manufacturer_id,
            size=item.size,
            price=item.price,
        )
        self._session.add(product)
        self._session.commit()
        self._session.refresh(product)

        created_item = self.get_stock_item(product.id)
        if created_item is None:
            raise RuntimeError("Created stock item could not be loaded")
        return created_item

    def update_stock_item(
        self,
        product_id: int,
        item: StockItemDraft,
    ) -> StockItem | None:
        product = self._session.get(ProductModel, product_id)
        if product is None:
            return None

        product.name = item.name
        product.category_id = item.category_id
        product.manufacturer_id = item.manufacturer_id
        product.size = item.size
        product.price = item.price
        self._session.commit()

        return self.get_stock_item(product_id)

    def delete_stock_item(self, product_id: int) -> bool:
        product = self._session.get(ProductModel, product_id)
        if product is None:
            return False

        self._session.delete(product)
        self._session.commit()
        return True

    def _load_quantities_by_product(self) -> dict[int, int]:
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

    @staticmethod
    def _to_business(product: ProductModel, quantity: int) -> StockItem:
        return StockItem(
            id=product.id,
            name=product.name or "",
            category=product.category.name if product.category else None,
            manufacturer=product.manufacturer.name if product.manufacturer else None,
            size=product.size,
            price=Decimal(product.price or 0),
            stocked_quantity=quantity,
        )
