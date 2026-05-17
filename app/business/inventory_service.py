from decimal import Decimal

from app.business.inventory import StockItem, Warehouse, WarehouseStockItem
from app.interfaces import (
    InventoryRepositoryInterface,
    InventoryServiceInterface,
    StockItemRecord,
    WarehouseRecord,
    WarehouseStockItemRecord,
)


class InventoryService(InventoryServiceInterface):
    def __init__(self, repository: InventoryRepositoryInterface) -> None:
        self._repository = repository

    def list_stock_items(self) -> list[StockItem]:
        return [self._to_business(item) for item in self._repository.list_stock_items()]

    def list_warehouses(self) -> list[Warehouse]:
        return [
            self._warehouse_to_business(warehouse)
            for warehouse in self._repository.list_warehouses()
        ]

    def list_warehouse_stock_items(self) -> list[WarehouseStockItem]:
        return [
            self._warehouse_stock_to_business(item)
            for item in self._repository.list_warehouse_stock_items()
        ]

    def get_stock_item(self, product_id: int) -> StockItem | None:
        item = self._repository.get_stock_item(product_id)
        if item is None:
            return None
        return self._to_business(item)

    def create_stock_item(
        self,
        name: str,
        size: str | None,
        price: Decimal,
        quantity: int,
        warehouse_id: int | None = None,
    ) -> StockItem:
        """Create product and initial stock."""
        if not name.strip():
            raise ValueError("Product name is required")
        if price < 0 or quantity < 0:
            raise ValueError("Price and quantity must be non-negative")

        created_item = self._repository.create_stock_item(
            name=name.strip(),
            category_id=None,
            manufacturer_id=None,
            size=(size.strip() or None) if size else None,
            price=price,
        )
        if quantity == 0 and warehouse_id is None:
            return self._to_business(created_item)

        stocked_item = self._repository.restock_stock_item(
            created_item.id,
            quantity,
            warehouse_id,
        )
        if stocked_item is None:
            raise RuntimeError("Created stock item could not be restocked")
        return self._to_business(stocked_item)

    def restock_stock_item(
        self,
        product_id: int,
        quantity: int,
        warehouse_id: int | None = None,
    ) -> StockItem | None:
        """Add quantity to existing stock."""
        if product_id <= 0 or quantity <= 0:
            raise ValueError("Product id and quantity must be positive")
        item = self._repository.restock_stock_item(product_id, quantity, warehouse_id)
        if item is None:
            return None
        return self._to_business(item)

    @staticmethod
    def _to_business(item: StockItemRecord) -> StockItem:
        """Convert persisted stock data into a domain model."""
        return StockItem(
            id=item.id,
            name=item.name,
            category=item.category,
            manufacturer=item.manufacturer,
            size=item.size,
            price=item.price,
            stocked_quantity=item.stocked_quantity,
        )

    @staticmethod
    def _warehouse_to_business(warehouse: WarehouseRecord) -> Warehouse:
        return Warehouse(id=warehouse.id, name=warehouse.name)

    @staticmethod
    def _warehouse_stock_to_business(
        item: WarehouseStockItemRecord,
    ) -> WarehouseStockItem:
        return WarehouseStockItem(
            warehouse=InventoryService._warehouse_to_business(item.warehouse),
            item=InventoryService._to_business(item.item),
        )
