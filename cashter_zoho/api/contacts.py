"""
Contacts API Module.
Manages customers and vendors in Zoho Books.
"""

from typing import Any, Optional

from cashter_zoho.api.base import BaseApi, AsyncBaseApi


class ContactsApi(BaseApi):
    """
    Synchronous Contacts API.
    Manages customers and vendors in Zoho Books.
    """

    def __init__(self, http: Any):
        super().__init__(http, "/contacts")

    def create(self, contact: dict) -> dict:
        """
        Create a new contact (customer/vendor).

        Args:
            contact: Contact data including contact_name, contact_type, etc.

        Returns:
            dict: Created contact data
        """
        response = self._http.post(self._base_path, data=contact)
        return response.get("contact", {})

    def get(self, contact_id: str) -> dict:
        """
        Get a contact by ID.

        Args:
            contact_id: The contact ID

        Returns:
            dict: Contact data
        """
        response = self._http.get(f"{self._base_path}/{contact_id}")
        return response.get("contact", {})

    def list(
        self,
        contact_name: Optional[str] = None,
        contact_type: Optional[str] = None,
        filter_by: Optional[str] = None,
        page: int = 1,
        per_page: int = 200,
        **kwargs: Any,
    ) -> dict:
        """
        List all contacts with optional filters.

        Args:
            contact_name: Filter by contact name
            contact_type: Filter by type ('customer' or 'vendor')
            filter_by: Status filter (e.g., 'Status.Active')
            page: Page number
            per_page: Results per page
            **kwargs: Additional filter parameters

        Returns:
            dict: List response with contacts and pagination
        """
        params = {
            "contact_name": contact_name,
            "contact_type": contact_type,
            "filter_by": filter_by,
            "page": page,
            "per_page": per_page,
            **kwargs,
        }
        return self._http.get(self._base_path, params=self._build_params(params))

    def update(self, contact_id: str, data: dict) -> dict:
        """
        Update a contact.

        Args:
            contact_id: The contact ID
            data: Updated contact data

        Returns:
            dict: Updated contact data
        """
        response = self._http.put(f"{self._base_path}/{contact_id}", data=data)
        return response.get("contact", {})

    def delete(self, contact_id: str) -> dict:
        """
        Delete a contact.

        Args:
            contact_id: The contact ID

        Returns:
            dict: Deletion response
        """
        return self._http.delete(f"{self._base_path}/{contact_id}")

    def mark_as_active(self, contact_id: str) -> dict:
        """Mark contact as active."""
        response = self._http.post(f"{self._base_path}/{contact_id}/active")
        return response.get("contact", {})

    def mark_as_inactive(self, contact_id: str) -> dict:
        """Mark contact as inactive."""
        response = self._http.post(f"{self._base_path}/{contact_id}/inactive")
        return response.get("contact", {})

    def enable_portal(self, contact_id: str) -> dict:
        """Enable customer portal for a contact."""
        return self._http.post(f"{self._base_path}/{contact_id}/portal/enable")

    def disable_portal(self, contact_id: str) -> dict:
        """Disable customer portal for a contact."""
        return self._http.post(f"{self._base_path}/{contact_id}/portal/disable")

    def send_statement(
        self,
        contact_id: str,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        to_mail_ids: Optional[list[str]] = None,
    ) -> dict:
        """
        Email a statement to the contact.

        Args:
            contact_id: The contact ID
            start_date: Statement start date (yyyy-mm-dd)
            end_date: Statement end date (yyyy-mm-dd)
            to_mail_ids: List of email addresses

        Returns:
            dict: Response
        """
        data = {
            "start_date": start_date,
            "end_date": end_date,
            "to_mail_ids": to_mail_ids,
        }
        return self._http.post(
            f"{self._base_path}/{contact_id}/statements/email",
            data={k: v for k, v in data.items() if v is not None},
        )

    def list_customers(self, **kwargs: Any) -> list[dict]:
        """Get all customers."""
        response = self.list(contact_type="customer", **kwargs)
        return response.get("contacts", [])

    def list_vendors(self, **kwargs: Any) -> list[dict]:
        """Get all vendors."""
        response = self.list(contact_type="vendor", **kwargs)
        return response.get("contacts", [])


class AsyncContactsApi(AsyncBaseApi):
    """
    Asynchronous Contacts API.
    Manages customers and vendors in Zoho Books.
    """

    def __init__(self, http: Any):
        super().__init__(http, "/contacts")

    async def create(self, contact: dict) -> dict:
        """Create a new contact (customer/vendor)."""
        response = await self._http.post(self._base_path, data=contact)
        return response.get("contact", {})

    async def get(self, contact_id: str) -> dict:
        """Get a contact by ID."""
        response = await self._http.get(f"{self._base_path}/{contact_id}")
        return response.get("contact", {})

    async def list(
        self,
        contact_name: Optional[str] = None,
        contact_type: Optional[str] = None,
        filter_by: Optional[str] = None,
        page: int = 1,
        per_page: int = 200,
        **kwargs: Any,
    ) -> dict:
        """List all contacts with optional filters."""
        params = {
            "contact_name": contact_name,
            "contact_type": contact_type,
            "filter_by": filter_by,
            "page": page,
            "per_page": per_page,
            **kwargs,
        }
        return await self._http.get(self._base_path, params=self._build_params(params))

    async def update(self, contact_id: str, data: dict) -> dict:
        """Update a contact."""
        response = await self._http.put(f"{self._base_path}/{contact_id}", data=data)
        return response.get("contact", {})

    async def delete(self, contact_id: str) -> dict:
        """Delete a contact."""
        return await self._http.delete(f"{self._base_path}/{contact_id}")

    async def mark_as_active(self, contact_id: str) -> dict:
        """Mark contact as active."""
        response = await self._http.post(f"{self._base_path}/{contact_id}/active")
        return response.get("contact", {})

    async def mark_as_inactive(self, contact_id: str) -> dict:
        """Mark contact as inactive."""
        response = await self._http.post(f"{self._base_path}/{contact_id}/inactive")
        return response.get("contact", {})

    async def enable_portal(self, contact_id: str) -> dict:
        """Enable customer portal for a contact."""
        return await self._http.post(f"{self._base_path}/{contact_id}/portal/enable")

    async def disable_portal(self, contact_id: str) -> dict:
        """Disable customer portal for a contact."""
        return await self._http.post(f"{self._base_path}/{contact_id}/portal/disable")

    async def list_customers(self, **kwargs: Any) -> list[dict]:
        """Get all customers."""
        response = await self.list(contact_type="customer", **kwargs)
        return response.get("contacts", [])

    async def list_vendors(self, **kwargs: Any) -> list[dict]:
        """Get all vendors."""
        response = await self.list(contact_type="vendor", **kwargs)
        return response.get("contacts", [])
