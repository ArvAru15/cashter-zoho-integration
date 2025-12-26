"""
Sales Orders API Module.
Manages sales orders in Zoho Books.
"""

from typing import Any, Optional

from cashter_zoho.api.base import BaseApi, AsyncBaseApi


class SalesOrdersApi(BaseApi):
    """
    Synchronous Sales Orders API.
    Manages sales orders in Zoho Books.
    """

    def __init__(self, http: Any):
        super().__init__(http, "/salesorders")

    def create(self, sales_order: dict) -> dict:
        """
        Create a new sales order.

        Args:
            sales_order: Sales order data including customer_id, line_items, etc.

        Returns:
            dict: Created sales order data
        """
        response = self._http.post(self._base_path, data=sales_order)
        return response.get("salesorder", {})

    def get(self, salesorder_id: str) -> dict:
        """
        Get a sales order by ID.

        Args:
            salesorder_id: The sales order ID

        Returns:
            dict: Sales order data
        """
        response = self._http.get(f"{self._base_path}/{salesorder_id}")
        return response.get("salesorder", {})

    def list(
        self,
        customer_id: Optional[str] = None,
        status: Optional[str] = None,
        date_start: Optional[str] = None,
        date_end: Optional[str] = None,
        page: int = 1,
        per_page: int = 200,
        **kwargs: Any,
    ) -> dict:
        """
        List all sales orders with optional filters.

        Args:
            customer_id: Filter by customer ID
            status: Filter by status (draft, open, invoiced, etc.)
            date_start: Filter by start date
            date_end: Filter by end date
            page: Page number
            per_page: Results per page
            **kwargs: Additional filter parameters

        Returns:
            dict: List response with sales orders and pagination
        """
        params = {
            "customer_id": customer_id,
            "status": status,
            "date_start": date_start,
            "date_end": date_end,
            "page": page,
            "per_page": per_page,
            **kwargs,
        }
        return self._http.get(self._base_path, params=self._build_params(params))

    def update(self, salesorder_id: str, data: dict) -> dict:
        """
        Update a sales order.

        Args:
            salesorder_id: The sales order ID
            data: Updated sales order data

        Returns:
            dict: Updated sales order data
        """
        response = self._http.put(f"{self._base_path}/{salesorder_id}", data=data)
        return response.get("salesorder", {})

    def delete(self, salesorder_id: str) -> dict:
        """
        Delete a sales order.

        Args:
            salesorder_id: The sales order ID

        Returns:
            dict: Deletion response
        """
        return self._http.delete(f"{self._base_path}/{salesorder_id}")

    def mark_as_open(self, salesorder_id: str) -> dict:
        """Mark sales order as open/confirmed."""
        response = self._http.post(f"{self._base_path}/{salesorder_id}/status/open")
        return response.get("salesorder", {})

    def void(self, salesorder_id: str) -> dict:
        """Void a sales order."""
        response = self._http.post(f"{self._base_path}/{salesorder_id}/status/void")
        return response.get("salesorder", {})

    def convert_to_invoice(self, salesorder_id: str) -> str:
        """
        Convert sales order to invoice.

        Args:
            salesorder_id: The sales order ID

        Returns:
            str: Created invoice ID
        """
        response = self._http.post(
            "/invoices/fromsalesorder",
            params={"salesorder_id": salesorder_id},
        )
        return response.get("invoice", {}).get("invoice_id", "")

    def email(
        self,
        salesorder_id: str,
        to_mail_ids: list[str],
        cc_mail_ids: Optional[list[str]] = None,
        subject: Optional[str] = None,
        body: Optional[str] = None,
    ) -> dict:
        """
        Email a sales order.

        Args:
            salesorder_id: The sales order ID
            to_mail_ids: List of recipient email addresses
            cc_mail_ids: List of CC email addresses
            subject: Email subject
            body: Email body

        Returns:
            dict: Response
        """
        data = {
            "to_mail_ids": to_mail_ids,
            "cc_mail_ids": cc_mail_ids,
            "subject": subject,
            "body": body,
        }
        return self._http.post(
            f"{self._base_path}/{salesorder_id}/email",
            data={k: v for k, v in data.items() if v is not None},
        )

    def list_by_customer(self, customer_id: str, **kwargs: Any) -> list[dict]:
        """Get sales orders by customer."""
        response = self.list(customer_id=customer_id, **kwargs)
        return response.get("salesorders", [])

    def list_open(self) -> list[dict]:
        """Get open sales orders."""
        response = self.list(status="open")
        return response.get("salesorders", [])


class AsyncSalesOrdersApi(AsyncBaseApi):
    """
    Asynchronous Sales Orders API.
    Manages sales orders in Zoho Books.
    """

    def __init__(self, http: Any):
        super().__init__(http, "/salesorders")

    async def create(self, sales_order: dict) -> dict:
        """Create a new sales order."""
        response = await self._http.post(self._base_path, data=sales_order)
        return response.get("salesorder", {})

    async def get(self, salesorder_id: str) -> dict:
        """Get a sales order by ID."""
        response = await self._http.get(f"{self._base_path}/{salesorder_id}")
        return response.get("salesorder", {})

    async def list(
        self,
        customer_id: Optional[str] = None,
        status: Optional[str] = None,
        date_start: Optional[str] = None,
        date_end: Optional[str] = None,
        page: int = 1,
        per_page: int = 200,
        **kwargs: Any,
    ) -> dict:
        """List all sales orders with optional filters."""
        params = {
            "customer_id": customer_id,
            "status": status,
            "date_start": date_start,
            "date_end": date_end,
            "page": page,
            "per_page": per_page,
            **kwargs,
        }
        return await self._http.get(self._base_path, params=self._build_params(params))

    async def update(self, salesorder_id: str, data: dict) -> dict:
        """Update a sales order."""
        response = await self._http.put(f"{self._base_path}/{salesorder_id}", data=data)
        return response.get("salesorder", {})

    async def delete(self, salesorder_id: str) -> dict:
        """Delete a sales order."""
        return await self._http.delete(f"{self._base_path}/{salesorder_id}")

    async def mark_as_open(self, salesorder_id: str) -> dict:
        """Mark sales order as open/confirmed."""
        response = await self._http.post(f"{self._base_path}/{salesorder_id}/status/open")
        return response.get("salesorder", {})

    async def void(self, salesorder_id: str) -> dict:
        """Void a sales order."""
        response = await self._http.post(f"{self._base_path}/{salesorder_id}/status/void")
        return response.get("salesorder", {})

    async def convert_to_invoice(self, salesorder_id: str) -> str:
        """Convert sales order to invoice."""
        response = await self._http.post(
            "/invoices/fromsalesorder",
            params={"salesorder_id": salesorder_id},
        )
        return response.get("invoice", {}).get("invoice_id", "")

    async def list_by_customer(self, customer_id: str, **kwargs: Any) -> list[dict]:
        """Get sales orders by customer."""
        response = await self.list(customer_id=customer_id, **kwargs)
        return response.get("salesorders", [])

    async def list_open(self) -> list[dict]:
        """Get open sales orders."""
        response = await self.list(status="open")
        return response.get("salesorders", [])
