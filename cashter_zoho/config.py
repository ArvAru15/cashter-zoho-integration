"""
Configuration management for Zoho Books API.
"""

from dataclasses import dataclass, field
from typing import Literal

ZohoRegion = Literal["us", "eu", "in", "au", "jp", "ca"]

ZOHO_ENDPOINTS: dict[str, dict[str, str]] = {
    "us": {
        "api": "https://www.zohoapis.com",
        "accounts": "https://accounts.zoho.com",
    },
    "eu": {
        "api": "https://www.zohoapis.eu",
        "accounts": "https://accounts.zoho.eu",
    },
    "in": {
        "api": "https://www.zohoapis.in",
        "accounts": "https://accounts.zoho.in",
    },
    "au": {
        "api": "https://www.zohoapis.com.au",
        "accounts": "https://accounts.zoho.com.au",
    },
    "jp": {
        "api": "https://www.zohoapis.jp",
        "accounts": "https://accounts.zoho.jp",
    },
    "ca": {
        "api": "https://www.zohoapis.ca",
        "accounts": "https://accounts.zoho.ca",
    },
}


@dataclass
class ZohoConfig:
    """Configuration for Zoho Books API client."""

    client_id: str
    client_secret: str
    refresh_token: str
    organization_id: str
    region: ZohoRegion = "in"
    timeout: int = 30
    debug: bool = False

    @property
    def api_base_url(self) -> str:
        """Get the API base URL for the configured region."""
        return ZOHO_ENDPOINTS[self.region]["api"]

    @property
    def accounts_url(self) -> str:
        """Get the accounts URL for the configured region."""
        return ZOHO_ENDPOINTS[self.region]["accounts"]
