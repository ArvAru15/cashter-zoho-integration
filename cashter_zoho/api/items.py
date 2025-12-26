"""
Items API Module.
Manages products and services in Zoho Books.
"""

from typing import Any, Optional

from cashter_zoho.api.base import BaseApi, AsyncBaseApi


class ItemsApi(BaseApi):
    """
    Synchronous Items API.
    Manages products and services in Zoho Books.
    """

    def __init__(self, http: Any):
        super().__init__(http, "/items")

    def create(self, item: dict) -> dict:
        """
        Create a new item.

        Args:
            item: Item data including name, rate, etc.

        Returns:
            dict: Created item data
        """
        response = self._http.post(self._base_path, data=item)
        return response.get("item", {})

    def get(self, item_id: str) -> dict:
        """
        Get an item by ID.

        Args:
            item_id: The item ID

        Returns:
            dict: Item data
        """
        response = self._http.get(f"{self._base_path}/{item_id}")
        return response.get("item", {})

    def list(
        self,
        name: Optional[str] = None,
        filter_by: Optional[str] = None,
        search_text: Optional[str] = None,
        page: int = 1,
        per_page: int = 200,
        **kwargs: Any,
    ) -> dict:
        """
        List all items with optional filters.

        Args:
            name: Filter by item name
            filter_by: Status filter (e.g., 'Status.Active')
            search_text: Search text
            page: Page number
            per_page: Results per page
            **kwargs: Additional filter parameters

        Returns:
            dict: List response with items and pagination
        """
        params = {
            "name": name,
            "filter_by": filter_by,
            "search_text": search_text,
            "page": page,
            "per_page": per_page,
            **kwargs,
        }
        return self._http.get(self._base_path, params=self._build_params(params))

    def update(self, item_id: str, data: dict) -> dict:
        """
        Update an item.

        Args:
            item_id: The item ID
            data: Updated item data

        Returns:
            dict: Updated item data
        """
        response = self._http.put(f"{self._base_path}/{item_id}", data=data)
        return response.get("item", {})

    def delete(self, item_id: str) -> dict:
        """
        Delete an item.

        Args:
            item_id: The item ID

        Returns:
            dict: Deletion response
        """
        return self._http.delete(f"{self._base_path}/{item_id}")

    def mark_as_active(self, item_id: str) -> dict:
        """Mark item as active."""
        response = self._http.post(f"{self._base_path}/{item_id}/active")
        return response.get("item", {})

    def mark_as_inactive(self, item_id: str) -> dict:
        """Mark item as inactive."""
        response = self._http.post(f"{self._base_path}/{item_id}/inactive")
        return response.get("item", {})

    def bulk_get(self, item_ids: list[str]) -> list[dict]:
        """
        Bulk fetch item details.

        Args:
            item_ids: List of item IDs

        Returns:
            list: List of items
        """
        response = self._http.get("/itemdetails", params={"item_ids": ",".join(item_ids)})
        return response.get("items", [])

    def search(self, search_text: str) -> list[dict]:
        """
        Search items by name or SKU.

        Args:
            search_text: Search text

        Returns:
            list: Matching items
        """
        response = self.list(search_text=search_text)
        return response.get("items", [])

    def get_by_sku(self, sku: str) -> Optional[dict]:
        """
        Get item by SKU.

        Args:
            sku: Stock keeping unit

        Returns:
            dict or None: Item data if found
        """
        items = self.search(sku)
        for item in items:
            if item.get("sku") == sku:
                return item
        return None

    def update_rate(self, item_id: str, new_rate: float) -> dict:
        """
        Update item price.

        Args:
            item_id: The item ID
            new_rate: New price

        Returns:
            dict: Updated item data
        """
        return self.update(item_id, {"rate": new_rate})


class AsyncItemsApi(AsyncBaseApi):
    """
    Asynchronous Items API.
    Manages products and services in Zoho Books.
    """

    def __init__(self, http: Any):
        super().__init__(http, "/items")

    async def create(self, item: dict) -> dict:
        """Create a new item."""
        response = await self._http.post(self._base_path, data=item)
        return response.get("item", {})

    async def get(self, item_id: str) -> dict:
        """Get an item by ID."""
        response = await self._http.get(f"{self._base_path}/{item_id}")
        return response.get("item", {})

    async def list(
        self,
        name: Optional[str] = None,
        filter_by: Optional[str] = None,
        search_text: Optional[str] = None,
        page: int = 1,
        per_page: int = 200,
        **kwargs: Any,
    ) -> dict:
        """List all items with optional filters."""
        params = {
            "name": name,
            "filter_by": filter_by,
            "search_text": search_text,
            "page": page,
            "per_page": per_page,
            **kwargs,
        }
        return await self._http.get(self._base_path, params=self._build_params(params))

    async def update(self, item_id: str, data: dict) -> dict:
        """Update an item."""
        response = await self._http.put(f"{self._base_path}/{item_id}", data=data)
        return response.get("item", {})

    async def delete(self, item_id: str) -> dict:
        """Delete an item."""
        return await self._http.delete(f"{self._base_path}/{item_id}")

    async def mark_as_active(self, item_id: str) -> dict:
        """Mark item as active."""
        response = await self._http.post(f"{self._base_path}/{item_id}/active")
        return response.get("item", {})

    async def mark_as_inactive(self, item_id: str) -> dict:
        """Mark item as inactive."""
        response = await self._http.post(f"{self._base_path}/{item_id}/inactive")
        return response.get("item", {})

    async def bulk_get(self, item_ids: list[str]) -> list[dict]:
        """Bulk fetch item details."""
        response = await self._http.get("/itemdetails", params={"item_ids": ",".join(item_ids)})
        return response.get("items", [])

    async def search(self, search_text: str) -> list[dict]:
        """Search items by name or SKU."""
        response = await self.list(search_text=search_text)
        return response.get("items", [])
