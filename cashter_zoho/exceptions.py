"""
Custom exceptions for Cashter-Zoho integration.
"""


class ZohoError(Exception):
    """Base exception for all Zoho-related errors."""

    pass


class ZohoAuthError(ZohoError):
    """Authentication-related errors."""

    pass


class ZohoApiError(ZohoError):
    """API request errors from Zoho Books."""

    def __init__(self, code: int, message: str, details: dict | None = None):
        self.code = code
        self.message = message
        self.details = details or {}
        super().__init__(f"[{code}] {message}")


class ZohoRateLimitError(ZohoError):
    """Rate limit exceeded error."""

    def __init__(self, retry_after: int | None = None):
        self.retry_after = retry_after
        message = "Rate limit exceeded"
        if retry_after:
            message += f". Retry after {retry_after} seconds"
        super().__init__(message)


class ZohoValidationError(ZohoError):
    """Validation error for request data."""

    def __init__(self, message: str, errors: list | None = None):
        self.errors = errors or []
        super().__init__(message)


class ZohoNotFoundError(ZohoError):
    """Resource not found error."""

    def __init__(self, resource: str, resource_id: str):
        self.resource = resource
        self.resource_id = resource_id
        super().__init__(f"{resource} with ID '{resource_id}' not found")
