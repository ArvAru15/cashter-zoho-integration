"""
Chart of Accounts API Module.
Manages accounts in Zoho Books.
"""

from typing import Any, Optional

from cashter_zoho.api.base import BaseApi, AsyncBaseApi


class AccountsApi(BaseApi):
    """
    Synchronous Accounts API.
    Manages chart of accounts in Zoho Books.
    """

    def __init__(self, http: Any):
        super().__init__(http, "/chartofaccounts")

    def create(self, account: dict) -> dict:
        """
        Create a new account.

        Args:
            account: Account data including account_name, account_type, etc.

        Returns:
            dict: Created account data
        """
        response = self._http.post(self._base_path, data=account)
        return response.get("account", {})

    def get(self, account_id: str) -> dict:
        """
        Get an account by ID.

        Args:
            account_id: The account ID

        Returns:
            dict: Account data
        """
        response = self._http.get(f"{self._base_path}/{account_id}")
        return response.get("account", {})

    def list(
        self,
        account_type: Optional[str] = None,
        filter_by: Optional[str] = None,
        page: int = 1,
        per_page: int = 200,
        **kwargs: Any,
    ) -> dict:
        """
        List all accounts with optional filters.

        Args:
            account_type: Filter by account type
            filter_by: Status filter
            page: Page number
            per_page: Results per page
            **kwargs: Additional filter parameters

        Returns:
            dict: List response with accounts and pagination
        """
        params = {
            "account_type": account_type,
            "filter_by": filter_by,
            "page": page,
            "per_page": per_page,
            **kwargs,
        }
        return self._http.get(self._base_path, params=self._build_params(params))

    def update(self, account_id: str, data: dict) -> dict:
        """
        Update an account.

        Args:
            account_id: The account ID
            data: Updated account data

        Returns:
            dict: Updated account data
        """
        response = self._http.put(f"{self._base_path}/{account_id}", data=data)
        return response.get("account", {})

    def delete(self, account_id: str) -> dict:
        """
        Delete an account.

        Args:
            account_id: The account ID

        Returns:
            dict: Deletion response
        """
        return self._http.delete(f"{self._base_path}/{account_id}")

    def mark_as_active(self, account_id: str) -> dict:
        """Mark account as active."""
        response = self._http.post(f"{self._base_path}/{account_id}/active")
        return response.get("account", {})

    def mark_as_inactive(self, account_id: str) -> dict:
        """Mark account as inactive."""
        response = self._http.post(f"{self._base_path}/{account_id}/inactive")
        return response.get("account", {})

    def list_by_type(self, account_type: str) -> list[dict]:
        """
        Get accounts by type.

        Args:
            account_type: Account type (income, expense, bank, etc.)

        Returns:
            list: Matching accounts
        """
        response = self.list(account_type=account_type)
        return response.get("chartofaccounts", [])

    def list_income_accounts(self) -> list[dict]:
        """Get all income accounts."""
        income = self.list_by_type("income")
        other_income = self.list_by_type("other_income")
        return income + other_income

    def list_expense_accounts(self) -> list[dict]:
        """Get all expense accounts."""
        expense = self.list_by_type("expense")
        other_expense = self.list_by_type("other_expense")
        cogs = self.list_by_type("cost_of_goods_sold")
        return expense + other_expense + cogs

    def list_bank_accounts(self) -> list[dict]:
        """Get all bank/cash accounts."""
        bank = self.list_by_type("bank")
        cash = self.list_by_type("cash")
        return bank + cash


class AsyncAccountsApi(AsyncBaseApi):
    """
    Asynchronous Accounts API.
    Manages chart of accounts in Zoho Books.
    """

    def __init__(self, http: Any):
        super().__init__(http, "/chartofaccounts")

    async def create(self, account: dict) -> dict:
        """Create a new account."""
        response = await self._http.post(self._base_path, data=account)
        return response.get("account", {})

    async def get(self, account_id: str) -> dict:
        """Get an account by ID."""
        response = await self._http.get(f"{self._base_path}/{account_id}")
        return response.get("account", {})

    async def list(
        self,
        account_type: Optional[str] = None,
        filter_by: Optional[str] = None,
        page: int = 1,
        per_page: int = 200,
        **kwargs: Any,
    ) -> dict:
        """List all accounts with optional filters."""
        params = {
            "account_type": account_type,
            "filter_by": filter_by,
            "page": page,
            "per_page": per_page,
            **kwargs,
        }
        return await self._http.get(self._base_path, params=self._build_params(params))

    async def update(self, account_id: str, data: dict) -> dict:
        """Update an account."""
        response = await self._http.put(f"{self._base_path}/{account_id}", data=data)
        return response.get("account", {})

    async def delete(self, account_id: str) -> dict:
        """Delete an account."""
        return await self._http.delete(f"{self._base_path}/{account_id}")

    async def mark_as_active(self, account_id: str) -> dict:
        """Mark account as active."""
        response = await self._http.post(f"{self._base_path}/{account_id}/active")
        return response.get("account", {})

    async def mark_as_inactive(self, account_id: str) -> dict:
        """Mark account as inactive."""
        response = await self._http.post(f"{self._base_path}/{account_id}/inactive")
        return response.get("account", {})

    async def list_by_type(self, account_type: str) -> list[dict]:
        """Get accounts by type."""
        response = await self.list(account_type=account_type)
        return response.get("chartofaccounts", [])

    async def list_income_accounts(self) -> list[dict]:
        """Get all income accounts."""
        income = await self.list_by_type("income")
        other_income = await self.list_by_type("other_income")
        return income + other_income

    async def list_expense_accounts(self) -> list[dict]:
        """Get all expense accounts."""
        expense = await self.list_by_type("expense")
        other_expense = await self.list_by_type("other_expense")
        cogs = await self.list_by_type("cost_of_goods_sold")
        return expense + other_expense + cogs

    async def list_bank_accounts(self) -> list[dict]:
        """Get all bank/cash accounts."""
        bank = await self.list_by_type("bank")
        cash = await self.list_by_type("cash")
        return bank + cash
