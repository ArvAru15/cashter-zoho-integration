# Cashter-Zoho Integration

A Python middleware layer providing API functions for integrating Cashter (B2B vegetable sales platform) with Zoho Books for financial tracking and management.

## Overview

Cashter is a B2B business focused on vegetable sales to businesses. This integration layer enables seamless data flow from Cashter (Firebase-based) to Zoho Books for:

- **Financial Tracking**: Track sales, payments, and expenses
- **Location-wise Management**: Monitor financials across different business locations
- **Customer Management**: Sync business customers between systems
- **Invoice Generation**: Automated invoice creation and management
- **Payment Tracking**: Record and reconcile customer payments

## Architecture

```
┌─────────────────┐     ┌──────────────────────┐     ┌─────────────────┐
│                 │     │                      │     │                 │
│    Cashter      │────▶│  Cashter-Zoho        │────▶│   Zoho Books    │
│   (Firebase)    │     │  Integration Layer   │     │     API v3      │
│                 │     │      (Python)        │     │                 │
└─────────────────┘     └──────────────────────┘     └─────────────────┘
```

## Tech Stack

- **Language**: Python 3.10+
- **HTTP Client**: httpx (async support)
- **Authentication**: OAuth 2.0 (Zoho)
- **Source Data**: Firebase (Firestore)
- **Target**: Zoho Books API v3

## Project Structure

```
cashter-zoho-integration/
├── cashter_zoho/
│   ├── __init__.py
│   ├── client.py              # Main ZohoBooks client
│   ├── auth/
│   │   ├── __init__.py
│   │   └── oauth.py           # OAuth 2.0 token management
│   ├── api/
│   │   ├── __init__.py
│   │   ├── contacts.py        # Customer/Vendor management
│   │   ├── items.py           # Products (vegetables) management
│   │   ├── invoices.py        # Invoice operations
│   │   ├── payments.py        # Payment tracking
│   │   ├── sales_orders.py    # Sales order management
│   │   └── accounts.py        # Chart of accounts
│   ├── models/
│   │   ├── __init__.py
│   │   └── *.py               # Pydantic models
│   └── utils/
│       ├── __init__.py
│       ├── http.py            # HTTP client wrapper
│       └── helpers.py         # Utility functions
├── tests/
│   └── ...                    # Test files
├── docs/
│   └── PLAN.md                # Implementation plan
├── .env.example               # Environment variables template
├── pyproject.toml             # Project configuration
├── requirements.txt           # Dependencies
└── README.md
```

## Zoho Books API Modules

This integration supports the following Zoho Books modules:

| Module | Purpose | Priority |
|--------|---------|----------|
| **Contacts** | Manage B2B customers (businesses) | High |
| **Items** | Vegetable products catalog | High |
| **Invoices** | Generate and manage sales invoices | High |
| **Customer Payments** | Track payment receipts | High |
| **Sales Orders** | Manage orders before invoicing | Medium |
| **Chart of Accounts** | Financial categorization | Medium |
| **Estimates** | Price quotes for customers | Low |
| **Credit Notes** | Handle returns/adjustments | Low |

## Environment Variables

```env
# Zoho OAuth Credentials
ZOHO_CLIENT_ID=your_client_id
ZOHO_CLIENT_SECRET=your_client_secret
ZOHO_REFRESH_TOKEN=your_refresh_token

# Zoho Organization
ZOHO_ORGANIZATION_ID=your_org_id

# Zoho API Region (us, eu, in, au, jp, ca)
ZOHO_REGION=in
```

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/cashter-zoho-integration.git
cd cashter-zoho-integration

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your Zoho credentials
```

## Quick Start

```python
from cashter_zoho import ZohoBooks

# Initialize client
zoho = ZohoBooks(
    client_id="your_client_id",
    client_secret="your_client_secret",
    refresh_token="your_refresh_token",
    organization_id="your_org_id",
    region="in"  # India region
)

# Create a customer (B2B business)
customer = zoho.contacts.create({
    "contact_name": "Fresh Mart Restaurant",
    "contact_type": "customer",
    "customer_sub_type": "business",
    "gst_no": "29ABCDE1234F1Z5",
    "billing_address": {
        "address": "123 Main St",
        "city": "Bangalore",
        "state": "Karnataka",
        "zip": "560001",
        "country": "India"
    }
})

# Create a vegetable item
item = zoho.items.create({
    "name": "Organic Tomatoes",
    "rate": 50.00,
    "unit": "kg",
    "product_type": "goods",
    "hsn_or_sac": "0702",
    "description": "Fresh organic tomatoes"
})

# Create an invoice
invoice = zoho.invoices.create({
    "customer_id": customer["contact_id"],
    "line_items": [
        {
            "item_id": item["item_id"],
            "quantity": 100,
            "rate": 50.00
        }
    ],
    "payment_terms": 30
})

# Record a payment
payment = zoho.payments.create({
    "customer_id": customer["contact_id"],
    "amount": 5000.00,
    "payment_mode": "Bank Transfer",
    "invoices": [
        {"invoice_id": invoice["invoice_id"], "amount_applied": 5000.00}
    ]
})
```

## Async Usage

```python
import asyncio
from cashter_zoho import AsyncZohoBooks

async def main():
    zoho = AsyncZohoBooks(
        client_id="your_client_id",
        client_secret="your_client_secret",
        refresh_token="your_refresh_token",
        organization_id="your_org_id",
    )

    # All methods are async
    customers = await zoho.contacts.list()
    print(customers)

asyncio.run(main())
```

## License

Private - Cashter Internal Use

## Contributing

Internal team only. Please follow the coding standards and submit PRs for review.
