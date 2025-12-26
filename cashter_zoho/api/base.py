"""
Base API class for common functionality.
"""

from typing import Any, Optional
from cashter_zoho.utils.helpers import build_query_params


class BaseApi:
    """Base class for synchronous API modules."""

    def __init__(self, http: Any, base_path: str):
        self._http = http
        self._base_path = base_path

    def _build_params(self, params: Optional[dict] = None) -> dict:
        """Build query parameters."""
        if params:
            return build_query_params(params)
        return {}


class AsyncBaseApi:
    """Base class for asynchronous API modules."""

    def __init__(self, http: Any, base_path: str):
        self._http = http
        self._base_path = base_path

    def _build_params(self, params: Optional[dict] = None) -> dict:
        """Build query parameters."""
        if params:
            return build_query_params(params)
        return {}
