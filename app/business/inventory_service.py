from decimal import Decimal

from app.business.interfaces import (
    InventoryRepositoryInterface,
    InventoryServiceInterface,
)
from app.business.inventory import StockItem, StockItemDraft


class InventoryService(InventoryServiceInterface):
    def __init__(self, repository: InventoryRepositoryInterface) -> None:
        self._repository = repository

    def list_stock_items(self) -> list[StockItem]:
        return list(self._repository.list_stock_items())

    def get_stock_item(self, product_id: int) -> StockItem | None:
        return self._repository.get_stock_item(product_id)

    def create_stock_item(
        self,
        name: str,
        size: str | None,
        price: Decimal,
        quantity: int,
    ) -> StockItem:
        """Create product and initial stock."""
        if not name.strip():
            raise ValueError("Product name is required")
        if price < 0 or quantity < 0:
            raise ValueError("Price and quantity must be non-negative")

        created_item = self._repository.create_stock_item(
            StockItemDraft(
                name=name.strip(),
                category_id=None,
                manufacturer_id=None,
                size=(size.strip() or None) if size else None,
                price=price,
            ),
        )
        if quantity == 0:
            return created_item

        stocked_item = self._repository.restock_stock_item(
            created_item.id,
            quantity,
        )
        if stocked_item is None:
            raise RuntimeError("Created stock item could not be restocked")
        return stocked_item

    def restock_stock_item(
        self,
        product_id: int,
        quantity: int,
    ) -> StockItem | None:
        """Add quantity to existing stock."""
        if product_id <= 0 or quantity <= 0:
            raise ValueError("Product id and quantity must be positive")
        return self._repository.restock_stock_item(product_id, quantity)
