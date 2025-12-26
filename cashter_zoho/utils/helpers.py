"""
Utility helper functions.
"""

import re
from datetime import datetime, date, timedelta
from typing import Any, Optional


def format_date(d: date | datetime) -> str:
    """
    Format a date to Zoho Books format (yyyy-mm-dd).

    Args:
        d: Date or datetime object

    Returns:
        str: Formatted date string
    """
    if isinstance(d, datetime):
        return d.strftime("%Y-%m-%d")
    return d.strftime("%Y-%m-%d")


def parse_date(date_string: str) -> date:
    """
    Parse a Zoho Books date string to date object.

    Args:
        date_string: Date string in yyyy-mm-dd format

    Returns:
        date: Parsed date object
    """
    return datetime.strptime(date_string, "%Y-%m-%d").date()


def today() -> str:
    """
    Get today's date in Zoho format.

    Returns:
        str: Today's date as yyyy-mm-dd
    """
    return format_date(date.today())


def calculate_due_date(invoice_date: date | str, payment_terms: int) -> str:
    """
    Calculate due date based on payment terms.

    Args:
        invoice_date: Invoice date (date object or yyyy-mm-dd string)
        payment_terms: Number of days for payment

    Returns:
        str: Due date as yyyy-mm-dd
    """
    if isinstance(invoice_date, str):
        invoice_date = parse_date(invoice_date)
    due_date = invoice_date + timedelta(days=payment_terms)
    return format_date(due_date)


def build_query_params(params: dict[str, Any]) -> dict[str, str]:
    """
    Build query parameters from a dict, removing None/empty values.

    Args:
        params: Dictionary of parameters

    Returns:
        dict: Cleaned parameters with string values
    """
    result: dict[str, str] = {}

    for key, value in params.items():
        if value is not None and value != "":
            if isinstance(value, bool):
                result[key] = str(value).lower()
            else:
                result[key] = str(value)

    return result


def is_valid_gst_number(gst_no: str) -> bool:
    """
    Validate GST number (India).

    GST format: 2 digits state code + 10 char PAN + 1 entity code + Z + 1 check digit

    Args:
        gst_no: GST number to validate

    Returns:
        bool: True if valid, False otherwise
    """
    gst_regex = r"^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z]{1}[1-9A-Z]{1}Z[0-9A-Z]{1}$"
    return bool(re.match(gst_regex, gst_no.upper()))


def chunk_list(lst: list, size: int) -> list[list]:
    """
    Chunk a list into smaller lists.

    Args:
        lst: List to chunk
        size: Size of each chunk

    Returns:
        list: List of chunks
    """
    return [lst[i : i + size] for i in range(0, len(lst), size)]


def clean_dict(d: dict[str, Any]) -> dict[str, Any]:
    """
    Remove None/empty values from a dictionary.

    Args:
        d: Dictionary to clean

    Returns:
        dict: Cleaned dictionary
    """
    return {k: v for k, v in d.items() if v is not None and v != ""}
