from app.business.interfaces import (
    InventoryRepositoryInterface,
    InventoryServiceInterface,
)
from app.business.inventory import StockItem


class InventoryService(InventoryServiceInterface):
    def __init__(self, repository: InventoryRepositoryInterface) -> None:
        self._repository = repository

    def list_stock_items(self) -> list[StockItem]:
        return list(self._repository.list_stock_items())

    def get_stock_item(self, product_id: int) -> StockItem | None:
        return self._repository.get_stock_item(product_id)
