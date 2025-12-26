"""
Customer Payments API Module.
Manages payment receipts in Zoho Books.
"""

from typing import Any, Optional

from cashter_zoho.api.base import BaseApi, AsyncBaseApi


class PaymentsApi(BaseApi):
    """
    Synchronous Payments API.
    Manages customer payment receipts in Zoho Books.
    """

    def __init__(self, http: Any):
        super().__init__(http, "/customerpayments")

    def create(self, payment: dict) -> dict:
        """
        Create a new payment.

        Args:
            payment: Payment data including customer_id, amount, etc.

        Returns:
            dict: Created payment data
        """
        response = self._http.post(self._base_path, data=payment)
        return response.get("payment", {})

    def get(self, payment_id: str) -> dict:
        """
        Get a payment by ID.

        Args:
            payment_id: The payment ID

        Returns:
            dict: Payment data
        """
        response = self._http.get(f"{self._base_path}/{payment_id}")
        return response.get("payment", {})

    def list(
        self,
        customer_id: Optional[str] = None,
        payment_mode: Optional[str] = None,
        date_start: Optional[str] = None,
        date_end: Optional[str] = None,
        page: int = 1,
        per_page: int = 200,
        **kwargs: Any,
    ) -> dict:
        """
        List all payments with optional filters.

        Args:
            customer_id: Filter by customer ID
            payment_mode: Filter by payment mode
            date_start: Filter by start date
            date_end: Filter by end date
            page: Page number
            per_page: Results per page
            **kwargs: Additional filter parameters

        Returns:
            dict: List response with payments and pagination
        """
        params = {
            "customer_id": customer_id,
            "payment_mode": payment_mode,
            "date_start": date_start,
            "date_end": date_end,
            "page": page,
            "per_page": per_page,
            **kwargs,
        }
        return self._http.get(self._base_path, params=self._build_params(params))

    def update(self, payment_id: str, data: dict) -> dict:
        """
        Update a payment.

        Args:
            payment_id: The payment ID
            data: Updated payment data

        Returns:
            dict: Updated payment data
        """
        response = self._http.put(f"{self._base_path}/{payment_id}", data=data)
        return response.get("payment", {})

    def delete(self, payment_id: str) -> dict:
        """
        Delete a payment.

        Args:
            payment_id: The payment ID

        Returns:
            dict: Deletion response
        """
        return self._http.delete(f"{self._base_path}/{payment_id}")

    def refund(
        self,
        payment_id: str,
        amount: float,
        date: Optional[str] = None,
        from_account_id: Optional[str] = None,
        description: Optional[str] = None,
    ) -> dict:
        """
        Refund a payment.

        Args:
            payment_id: The payment ID
            amount: Refund amount
            date: Refund date (yyyy-mm-dd)
            from_account_id: Account to debit
            description: Refund description

        Returns:
            dict: Refund response
        """
        data = {
            "amount": amount,
            "date": date,
            "from_account_id": from_account_id,
            "description": description,
        }
        return self._http.post(
            f"{self._base_path}/{payment_id}/refunds",
            data={k: v for k, v in data.items() if v is not None},
        )

    def list_by_customer(self, customer_id: str, **kwargs: Any) -> list[dict]:
        """Get payments by customer."""
        response = self.list(customer_id=customer_id, **kwargs)
        return response.get("customerpayments", [])

    def list_by_date_range(self, start_date: str, end_date: str) -> list[dict]:
        """Get payments by date range."""
        response = self.list(date_start=start_date, date_end=end_date)
        return response.get("customerpayments", [])

    def create_and_apply(
        self,
        customer_id: str,
        invoice_id: str,
        amount: float,
        payment_mode: str = "Bank Transfer",
        **kwargs: Any,
    ) -> dict:
        """
        Create payment and apply to invoice.

        Args:
            customer_id: Customer ID
            invoice_id: Invoice ID to apply payment to
            amount: Payment amount
            payment_mode: Payment mode
            **kwargs: Additional payment fields

        Returns:
            dict: Created payment data
        """
        payment_data = {
            "customer_id": customer_id,
            "amount": amount,
            "payment_mode": payment_mode,
            "invoices": [{"invoice_id": invoice_id, "amount_applied": amount}],
            **kwargs,
        }
        return self.create(payment_data)


class AsyncPaymentsApi(AsyncBaseApi):
    """
    Asynchronous Payments API.
    Manages customer payment receipts in Zoho Books.
    """

    def __init__(self, http: Any):
        super().__init__(http, "/customerpayments")

    async def create(self, payment: dict) -> dict:
        """Create a new payment."""
        response = await self._http.post(self._base_path, data=payment)
        return response.get("payment", {})

    async def get(self, payment_id: str) -> dict:
        """Get a payment by ID."""
        response = await self._http.get(f"{self._base_path}/{payment_id}")
        return response.get("payment", {})

    async def list(
        self,
        customer_id: Optional[str] = None,
        payment_mode: Optional[str] = None,
        date_start: Optional[str] = None,
        date_end: Optional[str] = None,
        page: int = 1,
        per_page: int = 200,
        **kwargs: Any,
    ) -> dict:
        """List all payments with optional filters."""
        params = {
            "customer_id": customer_id,
            "payment_mode": payment_mode,
            "date_start": date_start,
            "date_end": date_end,
            "page": page,
            "per_page": per_page,
            **kwargs,
        }
        return await self._http.get(self._base_path, params=self._build_params(params))

    async def update(self, payment_id: str, data: dict) -> dict:
        """Update a payment."""
        response = await self._http.put(f"{self._base_path}/{payment_id}", data=data)
        return response.get("payment", {})

    async def delete(self, payment_id: str) -> dict:
        """Delete a payment."""
        return await self._http.delete(f"{self._base_path}/{payment_id}")

    async def refund(
        self,
        payment_id: str,
        amount: float,
        date: Optional[str] = None,
        from_account_id: Optional[str] = None,
        description: Optional[str] = None,
    ) -> dict:
        """Refund a payment."""
        data = {
            "amount": amount,
            "date": date,
            "from_account_id": from_account_id,
            "description": description,
        }
        return await self._http.post(
            f"{self._base_path}/{payment_id}/refunds",
            data={k: v for k, v in data.items() if v is not None},
        )

    async def list_by_customer(self, customer_id: str, **kwargs: Any) -> list[dict]:
        """Get payments by customer."""
        response = await self.list(customer_id=customer_id, **kwargs)
        return response.get("customerpayments", [])

    async def create_and_apply(
        self,
        customer_id: str,
        invoice_id: str,
        amount: float,
        payment_mode: str = "Bank Transfer",
        **kwargs: Any,
    ) -> dict:
        """Create payment and apply to invoice."""
        payment_data = {
            "customer_id": customer_id,
            "amount": amount,
            "payment_mode": payment_mode,
            "invoices": [{"invoice_id": invoice_id, "amount_applied": amount}],
            **kwargs,
        }
        return await self.create(payment_data)
