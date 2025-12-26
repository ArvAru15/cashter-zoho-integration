"""
Invoices API Module.
Manages sales invoices in Zoho Books.
"""

from typing import Any, Optional

from cashter_zoho.api.base import BaseApi, AsyncBaseApi


class InvoicesApi(BaseApi):
    """
    Synchronous Invoices API.
    Manages sales invoices in Zoho Books.
    """

    def __init__(self, http: Any):
        super().__init__(http, "/invoices")

    def create(self, invoice: dict) -> dict:
        """
        Create a new invoice.

        Args:
            invoice: Invoice data including customer_id, line_items, etc.

        Returns:
            dict: Created invoice data
        """
        response = self._http.post(self._base_path, data=invoice)
        return response.get("invoice", {})

    def get(self, invoice_id: str) -> dict:
        """
        Get an invoice by ID.

        Args:
            invoice_id: The invoice ID

        Returns:
            dict: Invoice data
        """
        response = self._http.get(f"{self._base_path}/{invoice_id}")
        return response.get("invoice", {})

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
        List all invoices with optional filters.

        Args:
            customer_id: Filter by customer ID
            status: Filter by status (draft, sent, overdue, paid, etc.)
            date_start: Filter by start date
            date_end: Filter by end date
            page: Page number
            per_page: Results per page
            **kwargs: Additional filter parameters

        Returns:
            dict: List response with invoices and pagination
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

    def update(self, invoice_id: str, data: dict) -> dict:
        """
        Update an invoice.

        Args:
            invoice_id: The invoice ID
            data: Updated invoice data

        Returns:
            dict: Updated invoice data
        """
        response = self._http.put(f"{self._base_path}/{invoice_id}", data=data)
        return response.get("invoice", {})

    def delete(self, invoice_id: str) -> dict:
        """
        Delete an invoice (only draft invoices).

        Args:
            invoice_id: The invoice ID

        Returns:
            dict: Deletion response
        """
        return self._http.delete(f"{self._base_path}/{invoice_id}")

    def mark_as_sent(self, invoice_id: str) -> dict:
        """Mark invoice as sent."""
        response = self._http.post(f"{self._base_path}/{invoice_id}/status/sent")
        return response.get("invoice", {})

    def void(self, invoice_id: str) -> dict:
        """Void an invoice."""
        response = self._http.post(f"{self._base_path}/{invoice_id}/status/void")
        return response.get("invoice", {})

    def mark_as_draft(self, invoice_id: str) -> dict:
        """Convert to draft."""
        response = self._http.post(f"{self._base_path}/{invoice_id}/status/draft")
        return response.get("invoice", {})

    def email(
        self,
        invoice_id: str,
        to_mail_ids: list[str],
        cc_mail_ids: Optional[list[str]] = None,
        subject: Optional[str] = None,
        body: Optional[str] = None,
    ) -> dict:
        """
        Email an invoice.

        Args:
            invoice_id: The invoice ID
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
            f"{self._base_path}/{invoice_id}/email",
            data={k: v for k, v in data.items() if v is not None},
        )

    def send_payment_reminder(self, invoice_id: str) -> dict:
        """Send payment reminder."""
        return self._http.post(f"{self._base_path}/{invoice_id}/paymentreminder")

    def apply_credits(self, invoice_id: str, credits: list[dict]) -> dict:
        """
        Apply credits to an invoice.

        Args:
            invoice_id: The invoice ID
            credits: List of credit notes to apply
                     [{"creditnote_id": "...", "amount_applied": 100}]

        Returns:
            dict: Response
        """
        return self._http.post(
            f"{self._base_path}/{invoice_id}/credits",
            data={"apply_creditnotes": credits},
        )

    def write_off(self, invoice_id: str) -> dict:
        """Write off invoice balance."""
        return self._http.post(f"{self._base_path}/{invoice_id}/writeoff")

    def cancel_write_off(self, invoice_id: str) -> dict:
        """Cancel write off."""
        return self._http.post(f"{self._base_path}/{invoice_id}/writeoff/cancel")

    def submit(self, invoice_id: str) -> dict:
        """Submit for approval."""
        return self._http.post(f"{self._base_path}/{invoice_id}/submit")

    def approve(self, invoice_id: str) -> dict:
        """Approve invoice."""
        return self._http.post(f"{self._base_path}/{invoice_id}/approve")

    def create_from_sales_order(self, sales_order_id: str) -> dict:
        """
        Create invoice from sales order.

        Args:
            sales_order_id: The sales order ID

        Returns:
            dict: Created invoice data
        """
        response = self._http.post(
            f"{self._base_path}/fromsalesorder",
            params={"salesorder_id": sales_order_id},
        )
        return response.get("invoice", {})

    def list_by_customer(self, customer_id: str, **kwargs: Any) -> list[dict]:
        """Get invoices by customer."""
        response = self.list(customer_id=customer_id, **kwargs)
        return response.get("invoices", [])

    def list_overdue(self) -> list[dict]:
        """Get overdue invoices."""
        response = self.list(status="overdue")
        return response.get("invoices", [])

    def list_unpaid(self) -> list[dict]:
        """Get unpaid invoices."""
        response = self.list(filter_by="Status.Unpaid")
        return response.get("invoices", [])


class AsyncInvoicesApi(AsyncBaseApi):
    """
    Asynchronous Invoices API.
    Manages sales invoices in Zoho Books.
    """

    def __init__(self, http: Any):
        super().__init__(http, "/invoices")

    async def create(self, invoice: dict) -> dict:
        """Create a new invoice."""
        response = await self._http.post(self._base_path, data=invoice)
        return response.get("invoice", {})

    async def get(self, invoice_id: str) -> dict:
        """Get an invoice by ID."""
        response = await self._http.get(f"{self._base_path}/{invoice_id}")
        return response.get("invoice", {})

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
        """List all invoices with optional filters."""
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

    async def update(self, invoice_id: str, data: dict) -> dict:
        """Update an invoice."""
        response = await self._http.put(f"{self._base_path}/{invoice_id}", data=data)
        return response.get("invoice", {})

    async def delete(self, invoice_id: str) -> dict:
        """Delete an invoice (only draft invoices)."""
        return await self._http.delete(f"{self._base_path}/{invoice_id}")

    async def mark_as_sent(self, invoice_id: str) -> dict:
        """Mark invoice as sent."""
        response = await self._http.post(f"{self._base_path}/{invoice_id}/status/sent")
        return response.get("invoice", {})

    async def void(self, invoice_id: str) -> dict:
        """Void an invoice."""
        response = await self._http.post(f"{self._base_path}/{invoice_id}/status/void")
        return response.get("invoice", {})

    async def email(
        self,
        invoice_id: str,
        to_mail_ids: list[str],
        cc_mail_ids: Optional[list[str]] = None,
        subject: Optional[str] = None,
        body: Optional[str] = None,
    ) -> dict:
        """Email an invoice."""
        data = {
            "to_mail_ids": to_mail_ids,
            "cc_mail_ids": cc_mail_ids,
            "subject": subject,
            "body": body,
        }
        return await self._http.post(
            f"{self._base_path}/{invoice_id}/email",
            data={k: v for k, v in data.items() if v is not None},
        )

    async def list_by_customer(self, customer_id: str, **kwargs: Any) -> list[dict]:
        """Get invoices by customer."""
        response = await self.list(customer_id=customer_id, **kwargs)
        return response.get("invoices", [])

    async def list_overdue(self) -> list[dict]:
        """Get overdue invoices."""
        response = await self.list(status="overdue")
        return response.get("invoices", [])
