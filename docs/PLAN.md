# Implementation Plan: Cashter-Zoho Integration (Python)

## Executive Summary

This document outlines the implementation plan for creating a Python middleware layer that enables data flow from Cashter (Firebase-based B2B vegetable sales platform) to Zoho Books for financial management and tracking.

---

## Phase 1: Foundation Setup

### 1.1 Project Initialization
- [x] Create project structure
- [x] Initialize git repository
- [ ] Setup Python virtual environment
- [ ] Configure pyproject.toml
- [ ] Setup pytest for testing
- [ ] Configure linting (ruff/black)

### 1.2 Core Dependencies
```txt
# requirements.txt
httpx>=0.25.0          # Async HTTP client
pydantic>=2.5.0        # Data validation
python-dotenv>=1.0.0   # Environment variables

# Dev dependencies
pytest>=7.4.0
pytest-asyncio>=0.21.0
ruff>=0.1.0
black>=23.0.0
mypy>=1.7.0
```

---

## Phase 2: Authentication Module

### 2.1 OAuth 2.0 Implementation
- [ ] Create OAuth configuration dataclass
- [ ] Implement token storage mechanism
- [ ] Build token refresh logic (auto-refresh before expiry)
- [ ] Handle multi-region support (US, EU, IN, AU)
- [ ] Implement token revocation

### 2.2 Authentication Flow
```
1. Initial Setup (One-time):
   - Register app at Zoho Developer Console
   - Generate authorization code
   - Exchange code for refresh token

2. Runtime Flow:
   - Use refresh token to get access token
   - Access token valid for 1 hour
   - Auto-refresh 5 minutes before expiry
   - Store tokens securely
```

### 2.3 Key Files
- `cashter_zoho/auth/oauth.py` - Main OAuth handler
- `cashter_zoho/auth/token_store.py` - Token persistence
- `cashter_zoho/config.py` - Configuration management

---

## Phase 3: HTTP Client & Base Infrastructure

### 3.1 HTTP Client
- [ ] Create httpx client with async support
- [ ] Add automatic token injection
- [ ] Implement request retry logic
- [ ] Handle rate limiting (Zoho API limits)
- [ ] Add request/response logging

### 3.2 Error Handling
- [ ] Create custom exception classes
- [ ] Map Zoho error codes to meaningful messages
- [ ] Implement error recovery strategies

### 3.3 Regional Endpoints
```python
ZOHO_ENDPOINTS = {
    "us": "https://www.zohoapis.com",
    "eu": "https://www.zohoapis.eu",
    "in": "https://www.zohoapis.in",
    "au": "https://www.zohoapis.com.au",
    "jp": "https://www.zohoapis.jp",
    "ca": "https://www.zohoapis.ca",
}
```

---

## Phase 4: Core API Modules

### 4.1 Contacts Module (High Priority)
**Purpose**: Manage B2B customers (restaurants, hotels, retailers)

**Operations**:
- [ ] `create(contact)` - Create new customer/vendor
- [ ] `get(contact_id)` - Retrieve contact details
- [ ] `list(filters)` - List contacts with pagination
- [ ] `update(contact_id, data)` - Update contact info
- [ ] `delete(contact_id)` - Remove contact
- [ ] `mark_active(contact_id)` - Activate contact
- [ ] `mark_inactive(contact_id)` - Deactivate contact
- [ ] `enable_portal(contact_id)` - Enable customer portal
- [ ] `send_statement(contact_id)` - Email statement

**Key Fields for Cashter**:
```python
@dataclass
class CashterCustomer:
    contact_name: str           # Business name
    contact_type: str = "customer"
    customer_sub_type: str = "business"
    company_name: str = ""
    billing_address: Address = None
    shipping_address: Address = None   # Delivery address
    payment_terms: int = 0             # Credit period in days
    credit_limit: float = 0.0          # Max credit allowed
    gst_no: str = ""                   # GST number (India)
    contact_persons: list = None
    # Custom fields
    route_id: str = ""                 # Delivery route
    location_id: str = ""              # Cashter location
```

### 4.2 Items Module (High Priority)
**Purpose**: Manage vegetable products catalog

**Operations**:
- [ ] `create(item)` - Add new vegetable item
- [ ] `get(item_id)` - Get item details
- [ ] `list(filters)` - List items with search
- [ ] `update(item_id, data)` - Update item info
- [ ] `delete(item_id)` - Remove item
- [ ] `mark_active(item_id)` - Activate item
- [ ] `mark_inactive(item_id)` - Deactivate item
- [ ] `bulk_get(item_ids)` - Get multiple items

**Key Fields for Cashter**:
```python
@dataclass
class VegetableItem:
    name: str                    # e.g., "Tomatoes - Grade A"
    rate: float                  # Price per unit
    unit: str = "kg"            # kg, bunch, piece, crate
    sku: str = ""               # Stock keeping unit
    product_type: str = "goods"
    description: str = ""
    tax_id: str = ""            # GST tax rate
    hsn_or_sac: str = ""        # HSN code for vegetables
    is_taxable: bool = True
    # Custom fields
    category: str = ""          # Leafy, Root, Fruit vegetables
    shelf_life: str = ""        # Perishability info
```

### 4.3 Invoices Module (High Priority)
**Purpose**: Generate sales invoices for B2B customers

**Operations**:
- [ ] `create(invoice)` - Create new invoice
- [ ] `get(invoice_id)` - Get invoice details
- [ ] `list(filters)` - List invoices with filters
- [ ] `update(invoice_id, data)` - Update invoice
- [ ] `delete(invoice_id)` - Delete draft invoice
- [ ] `mark_as_sent(invoice_id)` - Mark as sent
- [ ] `void(invoice_id)` - Void invoice
- [ ] `email(invoice_id, options)` - Send via email
- [ ] `apply_credits(invoice_id, credits)` - Apply credit notes
- [ ] `write_off(invoice_id, amount)` - Write off bad debt
- [ ] `send_reminder(invoice_id)` - Payment reminder
- [ ] `get_pdf(invoice_id)` - Download PDF
- [ ] `create_from_sales_order(sales_order_id)` - Convert SO to invoice

### 4.4 Customer Payments Module (High Priority)
**Purpose**: Track payments received from customers

**Operations**:
- [ ] `create(payment)` - Record new payment
- [ ] `get(payment_id)` - Get payment details
- [ ] `list(filters)` - List payments
- [ ] `update(payment_id, data)` - Update payment
- [ ] `delete(payment_id)` - Delete payment
- [ ] `refund(payment_id, amount)` - Process refund

### 4.5 Sales Orders Module (Medium Priority)
**Purpose**: Manage orders before invoicing

**Operations**:
- [ ] `create(order)` - Create sales order
- [ ] `get(order_id)` - Get order details
- [ ] `list(filters)` - List orders
- [ ] `update(order_id, data)` - Update order
- [ ] `delete(order_id)` - Delete order
- [ ] `mark_as_confirmed(order_id)` - Confirm order
- [ ] `mark_as_void(order_id)` - Void order
- [ ] `convert_to_invoice(order_id)` - Create invoice from order

### 4.6 Chart of Accounts Module (Medium Priority)
**Purpose**: Location-wise financial tracking

**Operations**:
- [ ] `create(account)` - Create account
- [ ] `get(account_id)` - Get account details
- [ ] `list(filters)` - List accounts
- [ ] `update(account_id, data)` - Update account
- [ ] `delete(account_id)` - Delete account
- [ ] `mark_as_active(account_id)` - Activate
- [ ] `mark_as_inactive(account_id)` - Deactivate

---

## Phase 5: Pydantic Models

### 5.1 Core Models
- [ ] Define all Zoho Books entity models
- [ ] Create request/response models
- [ ] Add validation with Pydantic
- [ ] Export models for consumer usage

### 5.2 Model Structure
```
cashter_zoho/models/
├── __init__.py
├── contacts.py
├── items.py
├── invoices.py
├── payments.py
├── sales_orders.py
├── accounts.py
└── common.py        # Shared models (Address, etc.)
```

---

## Phase 6: Utility Functions

### 6.1 Helpers
- [ ] Date formatting (Zoho uses yyyy-mm-dd)
- [ ] Currency conversion utilities
- [ ] Pagination helpers
- [ ] Filter builders
- [ ] Response transformers

### 6.2 Validators
- [ ] Input validation before API calls
- [ ] Business rule validation
- [ ] GST number validation (India)

---

## Phase 7: Testing

### 7.1 Unit Tests
- [ ] Auth module tests
- [ ] HTTP client tests
- [ ] Each API module tests
- [ ] Utility function tests

### 7.2 Integration Tests
- [ ] End-to-end API flow tests
- [ ] Mock Zoho API responses
- [ ] Error scenario tests

---

## Phase 8: Documentation

### 8.1 Code Documentation
- [ ] Docstrings for all public methods
- [ ] Type hints throughout
- [ ] Example usage in docstrings

### 8.2 User Documentation
- [ ] Setup guide
- [ ] API reference
- [ ] Migration guide
- [ ] Troubleshooting guide

---

## Cashter-Specific Use Cases

### Use Case 1: Daily Sales Sync
```
Firebase Order → Sales Order → Invoice → Payment
```

### Use Case 2: New Customer Onboarding
```
Cashter Registration → Zoho Contact → Enable Portal
```

### Use Case 3: Product Catalog Sync
```
Cashter Products → Zoho Items (with pricing tiers)
```

### Use Case 4: Location-wise Reporting
```
Location → Chart of Accounts → Financial Reports
```

### Use Case 5: Payment Collection
```
Field Collection → Zoho Payment → Invoice Settlement
```

---

## API Rate Limits & Best Practices

### Zoho Books Limits
- **API calls**: Varies by plan (typically 1000-5000/day)
- **Concurrent requests**: Limited
- **File uploads**: Size limits apply

### Best Practices
1. Implement request queuing for bulk operations
2. Cache frequently accessed data (items, accounts)
3. Use webhooks for real-time sync where possible
4. Batch operations when possible
5. Implement exponential backoff for retries

---

## Phase Overview

| Phase | Description | Status |
|-------|-------------|--------|
| 1 | Foundation Setup | In Progress |
| 2 | Authentication Module | Pending |
| 3 | HTTP Client & Infrastructure | Pending |
| 4 | Core API Modules | Pending |
| 5 | Pydantic Models | Pending |
| 6 | Utility Functions | Pending |
| 7 | Testing | Pending |
| 8 | Documentation | Pending |

---

## Next Steps

1. Complete Phase 1 setup
2. Register application at Zoho Developer Console
3. Implement OAuth authentication
4. Build Contacts module (first API module)
5. Iterate through remaining modules

---

*Document Version: 1.1 (Python)*
*Last Updated: December 2024*
