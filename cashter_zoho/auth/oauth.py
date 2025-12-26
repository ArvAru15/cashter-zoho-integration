"""
OAuth 2.0 Authentication Handler for Zoho Books API.
"""

import time
import httpx
from typing import Optional

from cashter_zoho.config import ZohoConfig
from cashter_zoho.exceptions import ZohoAuthError


class ZohoAuth:
    """
    Handles OAuth 2.0 authentication for Zoho Books API.

    Manages access token lifecycle including:
    - Token refresh using refresh token
    - Token caching with expiry management
    - Auto-refresh before token expires
    """

    def __init__(self, config: ZohoConfig):
        self.config = config
        self._access_token: Optional[str] = None
        self._token_expiry: float = 0

    def get_access_token(self) -> str:
        """
        Get a valid access token, refreshing if necessary.

        Returns:
            str: Valid access token

        Raises:
            ZohoAuthError: If token refresh fails
        """
        # Check if we have a valid token (with 5 min buffer)
        if self._access_token and time.time() < self._token_expiry - 300:
            return self._access_token

        # Refresh the token
        self._refresh_access_token()
        return self._access_token  # type: ignore

    def _refresh_access_token(self) -> dict:
        """
        Refresh the access token using the refresh token.

        Returns:
            dict: Token response from Zoho

        Raises:
            ZohoAuthError: If refresh fails
        """
        url = f"{self.config.accounts_url}/oauth/v2/token"

        data = {
            "grant_type": "refresh_token",
            "client_id": self.config.client_id,
            "client_secret": self.config.client_secret,
            "refresh_token": self.config.refresh_token,
        }

        try:
            response = httpx.post(url, data=data, timeout=30)
            response.raise_for_status()
            token_data = response.json()

            if "error" in token_data:
                raise ZohoAuthError(f"Token refresh failed: {token_data.get('error')}")

            self._access_token = token_data["access_token"]
            # Token expires in 1 hour (3600 seconds)
            expires_in = token_data.get("expires_in", 3600)
            self._token_expiry = time.time() + expires_in

            if self.config.debug:
                print("[ZohoAuth] Access token refreshed successfully")

            return token_data

        except httpx.HTTPStatusError as e:
            raise ZohoAuthError(f"Failed to refresh access token: {e.response.text}")
        except Exception as e:
            raise ZohoAuthError(f"Failed to refresh access token: {str(e)}")

    async def get_access_token_async(self) -> str:
        """
        Get a valid access token asynchronously, refreshing if necessary.

        Returns:
            str: Valid access token

        Raises:
            ZohoAuthError: If token refresh fails
        """
        # Check if we have a valid token (with 5 min buffer)
        if self._access_token and time.time() < self._token_expiry - 300:
            return self._access_token

        # Refresh the token
        await self._refresh_access_token_async()
        return self._access_token  # type: ignore

    async def _refresh_access_token_async(self) -> dict:
        """
        Refresh the access token asynchronously using the refresh token.

        Returns:
            dict: Token response from Zoho

        Raises:
            ZohoAuthError: If refresh fails
        """
        url = f"{self.config.accounts_url}/oauth/v2/token"

        data = {
            "grant_type": "refresh_token",
            "client_id": self.config.client_id,
            "client_secret": self.config.client_secret,
            "refresh_token": self.config.refresh_token,
        }

        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(url, data=data, timeout=30)
                response.raise_for_status()
                token_data = response.json()

            if "error" in token_data:
                raise ZohoAuthError(f"Token refresh failed: {token_data.get('error')}")

            self._access_token = token_data["access_token"]
            # Token expires in 1 hour (3600 seconds)
            expires_in = token_data.get("expires_in", 3600)
            self._token_expiry = time.time() + expires_in

            if self.config.debug:
                print("[ZohoAuth] Access token refreshed successfully")

            return token_data

        except httpx.HTTPStatusError as e:
            raise ZohoAuthError(f"Failed to refresh access token: {e.response.text}")
        except Exception as e:
            raise ZohoAuthError(f"Failed to refresh access token: {str(e)}")

    def revoke_token(self, token: str) -> None:
        """
        Revoke a token.

        Args:
            token: The token to revoke

        Raises:
            ZohoAuthError: If revocation fails
        """
        url = f"{self.config.accounts_url}/oauth/v2/token/revoke"

        try:
            response = httpx.post(url, params={"token": token}, timeout=30)
            response.raise_for_status()

            if self.config.debug:
                print("[ZohoAuth] Token revoked successfully")

        except Exception as e:
            raise ZohoAuthError(f"Failed to revoke token: {str(e)}")

    def clear_token(self) -> None:
        """Clear cached token (useful for testing or forcing refresh)."""
        self._access_token = None
        self._token_expiry = 0
