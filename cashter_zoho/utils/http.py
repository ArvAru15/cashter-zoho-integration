"""
HTTP Client for Zoho Books API.
"""

import httpx
from typing import Any, Optional

from cashter_zoho.auth.oauth import ZohoAuth
from cashter_zoho.config import ZohoConfig
from cashter_zoho.exceptions import ZohoApiError, ZohoRateLimitError


class HttpClient:
    """
    Synchronous HTTP client for Zoho Books API.
    Handles authentication, request formatting, and error handling.
    """

    def __init__(self, auth: ZohoAuth, config: ZohoConfig):
        self._auth = auth
        self._config = config
        self._base_url = f"{config.api_base_url}/books/v3"
        self._client = httpx.Client(timeout=config.timeout)

    def _get_headers(self) -> dict[str, str]:
        """Get request headers with authentication."""
        token = self._auth.get_access_token()
        return {
            "Authorization": f"Zoho-oauthtoken {token}",
            "Content-Type": "application/json",
        }

    def _get_params(self, params: Optional[dict] = None) -> dict:
        """Get request parameters with organization_id."""
        base_params = {"organization_id": self._config.organization_id}
        if params:
            base_params.update(params)
        return base_params

    def _handle_response(self, response: httpx.Response) -> dict:
        """Handle API response and raise appropriate errors."""
        # Handle rate limiting
        if response.status_code == 429:
            retry_after = response.headers.get("Retry-After")
            raise ZohoRateLimitError(int(retry_after) if retry_after else None)

        # Parse response
        try:
            data = response.json()
        except Exception:
            response.raise_for_status()
            return {}

        # Check for Zoho-specific errors
        if data.get("code") != 0:
            raise ZohoApiError(
                code=data.get("code", -1),
                message=data.get("message", "Unknown error"),
                details=data,
            )

        return data

    def get(self, endpoint: str, params: Optional[dict] = None) -> dict:
        """Make a GET request."""
        url = f"{self._base_url}{endpoint}"
        response = self._client.get(
            url,
            headers=self._get_headers(),
            params=self._get_params(params),
        )
        return self._handle_response(response)

    def post(
        self,
        endpoint: str,
        data: Optional[dict] = None,
        params: Optional[dict] = None,
    ) -> dict:
        """Make a POST request."""
        url = f"{self._base_url}{endpoint}"
        response = self._client.post(
            url,
            headers=self._get_headers(),
            params=self._get_params(params),
            json=data,
        )
        return self._handle_response(response)

    def put(
        self,
        endpoint: str,
        data: Optional[dict] = None,
        params: Optional[dict] = None,
    ) -> dict:
        """Make a PUT request."""
        url = f"{self._base_url}{endpoint}"
        response = self._client.put(
            url,
            headers=self._get_headers(),
            params=self._get_params(params),
            json=data,
        )
        return self._handle_response(response)

    def delete(self, endpoint: str, params: Optional[dict] = None) -> dict:
        """Make a DELETE request."""
        url = f"{self._base_url}{endpoint}"
        response = self._client.delete(
            url,
            headers=self._get_headers(),
            params=self._get_params(params),
        )
        return self._handle_response(response)

    def close(self) -> None:
        """Close the HTTP client."""
        self._client.close()


class AsyncHttpClient:
    """
    Asynchronous HTTP client for Zoho Books API.
    Handles authentication, request formatting, and error handling.
    """

    def __init__(self, auth: ZohoAuth, config: ZohoConfig):
        self._auth = auth
        self._config = config
        self._base_url = f"{config.api_base_url}/books/v3"
        self._client = httpx.AsyncClient(timeout=config.timeout)

    async def _get_headers(self) -> dict[str, str]:
        """Get request headers with authentication."""
        token = await self._auth.get_access_token_async()
        return {
            "Authorization": f"Zoho-oauthtoken {token}",
            "Content-Type": "application/json",
        }

    def _get_params(self, params: Optional[dict] = None) -> dict:
        """Get request parameters with organization_id."""
        base_params = {"organization_id": self._config.organization_id}
        if params:
            base_params.update(params)
        return base_params

    def _handle_response(self, response: httpx.Response) -> dict:
        """Handle API response and raise appropriate errors."""
        # Handle rate limiting
        if response.status_code == 429:
            retry_after = response.headers.get("Retry-After")
            raise ZohoRateLimitError(int(retry_after) if retry_after else None)

        # Parse response
        try:
            data = response.json()
        except Exception:
            response.raise_for_status()
            return {}

        # Check for Zoho-specific errors
        if data.get("code") != 0:
            raise ZohoApiError(
                code=data.get("code", -1),
                message=data.get("message", "Unknown error"),
                details=data,
            )

        return data

    async def get(self, endpoint: str, params: Optional[dict] = None) -> dict:
        """Make a GET request."""
        url = f"{self._base_url}{endpoint}"
        headers = await self._get_headers()
        response = await self._client.get(
            url,
            headers=headers,
            params=self._get_params(params),
        )
        return self._handle_response(response)

    async def post(
        self,
        endpoint: str,
        data: Optional[dict] = None,
        params: Optional[dict] = None,
    ) -> dict:
        """Make a POST request."""
        url = f"{self._base_url}{endpoint}"
        headers = await self._get_headers()
        response = await self._client.post(
            url,
            headers=headers,
            params=self._get_params(params),
            json=data,
        )
        return self._handle_response(response)

    async def put(
        self,
        endpoint: str,
        data: Optional[dict] = None,
        params: Optional[dict] = None,
    ) -> dict:
        """Make a PUT request."""
        url = f"{self._base_url}{endpoint}"
        headers = await self._get_headers()
        response = await self._client.put(
            url,
            headers=headers,
            params=self._get_params(params),
            json=data,
        )
        return self._handle_response(response)

    async def delete(self, endpoint: str, params: Optional[dict] = None) -> dict:
        """Make a DELETE request."""
        url = f"{self._base_url}{endpoint}"
        headers = await self._get_headers()
        response = await self._client.delete(
            url,
            headers=headers,
            params=self._get_params(params),
        )
        return self._handle_response(response)

    async def close(self) -> None:
        """Close the HTTP client."""
        await self._client.aclose()
