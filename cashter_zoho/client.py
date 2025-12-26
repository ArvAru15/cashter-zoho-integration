"""
Main ZohoBooks client class.
Provides access to all API modules.
"""

from cashter_zoho.auth.oauth import ZohoAuth
from cashter_zoho.config import ZohoConfig
from cashter_zoho.utils.http import HttpClient, AsyncHttpClient
from cashter_zoho.api.contacts import ContactsApi, AsyncContactsApi
from cashter_zoho.api.items import ItemsApi, AsyncItemsApi
from cashter_zoho.api.invoices import InvoicesApi, AsyncInvoicesApi
from cashter_zoho.api.payments import PaymentsApi, AsyncPaymentsApi
from cashter_zoho.api.sales_orders import SalesOrdersApi, AsyncSalesOrdersApi
from cashter_zoho.api.accounts import AccountsApi, AsyncAccountsApi


class ZohoBooks:
    """
    Synchronous Zoho Books API client.

    Example:
        ```python
        zoho = ZohoBooks(
            client_id="your_client_id",
            client_secret="your_client_secret",
            refresh_token="your_refresh_token",
            organization_id="your_org_id",
            region="in"
        )

        # Create a customer
        customer = zoho.contacts.create({
            "contact_name": "Test Customer",
            "contact_type": "customer"
        })
        ```
    """

    def __init__(
        self,
        client_id: str,
        client_secret: str,
        refresh_token: str,
        organization_id: str,
        region: str = "in",
        timeout: int = 30,
        debug: bool = False,
    ):
        self.config = ZohoConfig(
            client_id=client_id,
            client_secret=client_secret,
            refresh_token=refresh_token,
            organization_id=organization_id,
            region=region,  # type: ignore
            timeout=timeout,
            debug=debug,
        )
        self._auth = ZohoAuth(self.config)
        self._http = HttpClient(self._auth, self.config)

        # Initialize API modules
        self.contacts = ContactsApi(self._http)
        self.items = ItemsApi(self._http)
        self.invoices = InvoicesApi(self._http)
        self.payments = PaymentsApi(self._http)
        self.sales_orders = SalesOrdersApi(self._http)
        self.accounts = AccountsApi(self._http)

    def get_auth(self) -> ZohoAuth:
        """Get the authentication handler for manual token operations."""
        return self._auth

    def get_http_client(self) -> HttpClient:
        """Get the HTTP client for custom requests."""
        return self._http


class AsyncZohoBooks:
    """
    Asynchronous Zoho Books API client.

    Example:
        ```python
        import asyncio

        async def main():
            zoho = AsyncZohoBooks(
                client_id="your_client_id",
                client_secret="your_client_secret",
                refresh_token="your_refresh_token",
                organization_id="your_org_id",
            )

            # Create a customer
            customer = await zoho.contacts.create({
                "contact_name": "Test Customer",
                "contact_type": "customer"
            })

        asyncio.run(main())
        ```
    """

    def __init__(
        self,
        client_id: str,
        client_secret: str,
        refresh_token: str,
        organization_id: str,
        region: str = "in",
        timeout: int = 30,
        debug: bool = False,
    ):
        self.config = ZohoConfig(
            client_id=client_id,
            client_secret=client_secret,
            refresh_token=refresh_token,
            organization_id=organization_id,
            region=region,  # type: ignore
            timeout=timeout,
            debug=debug,
        )
        self._auth = ZohoAuth(self.config)
        self._http = AsyncHttpClient(self._auth, self.config)

        # Initialize API modules
        self.contacts = AsyncContactsApi(self._http)
        self.items = AsyncItemsApi(self._http)
        self.invoices = AsyncInvoicesApi(self._http)
        self.payments = AsyncPaymentsApi(self._http)
        self.sales_orders = AsyncSalesOrdersApi(self._http)
        self.accounts = AsyncAccountsApi(self._http)

    def get_auth(self) -> ZohoAuth:
        """Get the authentication handler for manual token operations."""
        return self._auth

    def get_http_client(self) -> AsyncHttpClient:
        """Get the HTTP client for custom requests."""
        return self._http

    async def close(self) -> None:
        """Close the HTTP client."""
        await self._http.close()
