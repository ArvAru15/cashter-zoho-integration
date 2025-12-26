# Next Steps: Getting Started with Cashter-Zoho Integration

This guide walks you through setting up and using the Cashter-Zoho integration.

---

## Step 1: Register Your Zoho Application

### 1.1 Create a Zoho Developer Account
1. Go to [Zoho API Console](https://api-console.zoho.com/)
2. Sign in with your Zoho Books account credentials
3. Click **"Add Client"**

### 1.2 Register Your Application
1. Select **"Self Client"** (recommended for server-to-server integration)
2. Fill in the details:
   - **Client Name**: `Cashter Integration`
   - **Homepage URL**: `https://cashter.com` (or your domain)
   - **Authorized Redirect URIs**: `http://localhost:3000/callback`
3. Click **"Create"**
4. Note down your:
   - **Client ID**
   - **Client Secret**

---

## Step 2: Generate OAuth Tokens

### 2.1 Generate Authorization Code (Grant Token)
1. In the API Console, go to your Self Client
2. Click **"Generate Code"** tab
3. Enter the required scopes:
   ```
   ZohoBooks.fullaccess.all
   ```
   Or for specific modules:
   ```
   ZohoBooks.contacts.CREATE,ZohoBooks.contacts.READ,ZohoBooks.contacts.UPDATE,ZohoBooks.contacts.DELETE,ZohoBooks.invoices.CREATE,ZohoBooks.invoices.READ,ZohoBooks.invoices.UPDATE,ZohoBooks.invoices.DELETE,ZohoBooks.customerpayments.CREATE,ZohoBooks.customerpayments.READ,ZohoBooks.settings.READ,ZohoBooks.settings.CREATE
   ```
4. Select **Time Duration**: Choose the longest available
5. Select **Scope Description**: `Cashter Integration`
6. Click **"Create"**
7. Copy the generated **Grant Token** (valid for only 2-3 minutes!)

### 2.2 Exchange Grant Token for Refresh Token
Run this command immediately after getting the grant token:

```bash
curl -X POST "https://accounts.zoho.in/oauth/v2/token" \
  -d "grant_type=authorization_code" \
  -d "client_id=YOUR_CLIENT_ID" \
  -d "client_secret=YOUR_CLIENT_SECRET" \
  -d "code=YOUR_GRANT_TOKEN"
```

**For different regions, use:**
- India: `accounts.zoho.in`
- US: `accounts.zoho.com`
- EU: `accounts.zoho.eu`
- Australia: `accounts.zoho.com.au`

**Response:**
```json
{
  "access_token": "1000.xxxx.xxxx",
  "refresh_token": "1000.xxxx.xxxx",
  "api_domain": "https://www.zohoapis.in",
  "token_type": "Bearer",
  "expires_in": 3600
}
```

Save the **refresh_token** - this is what you'll use in your configuration.

---

## Step 3: Get Your Organization ID

### Option A: From Zoho Books UI
1. Log in to [Zoho Books](https://books.zoho.in)
2. Go to **Settings** (gear icon) → **Organization Profile**
3. Find the **Organization ID** at the bottom of the page

### Option B: Via API
```bash
curl -X GET "https://www.zohoapis.in/books/v3/organizations" \
  -H "Authorization: Zoho-oauthtoken YOUR_ACCESS_TOKEN"
```

---

## Step 4: Configure Environment

### 4.1 Create Environment File
```bash
cd /Users/arvind/Documents/Cashter-Zoho
cp .env.example .env
```

### 4.2 Edit `.env` File
```env
# Zoho OAuth Credentials
ZOHO_CLIENT_ID=1000.XXXXXXXXXXXXXXXXXXXXXXX
ZOHO_CLIENT_SECRET=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
ZOHO_REFRESH_TOKEN=1000.xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Zoho Organization
ZOHO_ORGANIZATION_ID=123456789

# Zoho API Region (use 'in' for India)
ZOHO_REGION=in

# Optional: Logging
LOG_LEVEL=info
```

---

## Step 5: Install Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate     # On Windows

# Install dependencies
pip install -r requirements.txt
```

---

## Step 6: Test the Integration

### 6.1 Create a Test Script
Create a file `test_connection.py`:

```python
import os
from dotenv import load_dotenv
from cashter_zoho import ZohoBooks

# Load environment variables
load_dotenv()

# Initialize client
zoho = ZohoBooks(
    client_id=os.getenv("ZOHO_CLIENT_ID"),
    client_secret=os.getenv("ZOHO_CLIENT_SECRET"),
    refresh_token=os.getenv("ZOHO_REFRESH_TOKEN"),
    organization_id=os.getenv("ZOHO_ORGANIZATION_ID"),
    region=os.getenv("ZOHO_REGION", "in"),
    debug=True
)

# Test: List contacts
try:
    response = zoho.contacts.list(per_page=5)
    contacts = response.get("contacts", [])
    print(f"✅ Connection successful! Found {len(contacts)} contacts.")
    for contact in contacts:
        print(f"  - {contact.get('contact_name')}")
except Exception as e:
    print(f"❌ Error: {e}")
```

### 6.2 Run the Test
```bash
python test_connection.py
```

---

## Step 7: Common Use Cases for Cashter

### 7.1 Create a B2B Customer
```python
customer = zoho.contacts.create({
    "contact_name": "Green Valley Restaurant",
    "contact_type": "customer",
    "customer_sub_type": "business",
    "company_name": "Green Valley Foods Pvt Ltd",
    "gst_no": "29ABCDE1234F1Z5",
    "payment_terms": 30,
    "credit_limit": 50000,
    "billing_address": {
        "address": "123 MG Road",
        "city": "Bangalore",
        "state": "Karnataka",
        "zip": "560001",
        "country": "India"
    },
    "shipping_address": {
        "address": "123 MG Road",
        "city": "Bangalore",
        "state": "Karnataka",
        "zip": "560001",
        "country": "India"
    },
    "contact_persons": [
        {
            "first_name": "Rajesh",
            "last_name": "Kumar",
            "email": "rajesh@greenvalley.com",
            "phone": "9876543210",
            "is_primary_contact": True
        }
    ]
})
print(f"Created customer: {customer['contact_id']}")
```

### 7.2 Create Vegetable Items
```python
# Create a vegetable item
tomato = zoho.items.create({
    "name": "Tomatoes - Grade A",
    "rate": 45.00,
    "unit": "kg",
    "sku": "VEG-TOM-A",
    "product_type": "goods",
    "hsn_or_sac": "0702",
    "is_taxable": True,
    "tax_id": "YOUR_TAX_ID",  # GST tax ID
    "description": "Fresh Grade A tomatoes"
})

onion = zoho.items.create({
    "name": "Onions - Red",
    "rate": 35.00,
    "unit": "kg",
    "sku": "VEG-ONI-R",
    "product_type": "goods",
    "hsn_or_sac": "0703",
    "is_taxable": True,
    "description": "Fresh red onions"
})
```

### 7.3 Create an Invoice
```python
from cashter_zoho.utils.helpers import today, calculate_due_date

invoice = zoho.invoices.create({
    "customer_id": customer["contact_id"],
    "date": today(),
    "payment_terms": 30,
    "reference_number": "CASHTER-ORD-001",
    "line_items": [
        {
            "item_id": tomato["item_id"],
            "quantity": 50,
            "rate": 45.00,
            "description": "Fresh tomatoes - 50 kg"
        },
        {
            "item_id": onion["item_id"],
            "quantity": 30,
            "rate": 35.00,
            "description": "Red onions - 30 kg"
        }
    ],
    "notes": "Thank you for your business!"
})
print(f"Created invoice: {invoice['invoice_number']} - Total: ₹{invoice['total']}")
```

### 7.4 Record a Payment
```python
payment = zoho.payments.create({
    "customer_id": customer["contact_id"],
    "amount": 3000.00,
    "date": today(),
    "payment_mode": "UPI",
    "reference_number": "UPI-TXN-123456",
    "invoices": [
        {
            "invoice_id": invoice["invoice_id"],
            "amount_applied": 3000.00
        }
    ]
})
print(f"Payment recorded: {payment['payment_id']}")
```

### 7.5 Check Overdue Invoices
```python
overdue = zoho.invoices.list_overdue()
print(f"Overdue invoices: {len(overdue)}")
for inv in overdue:
    print(f"  - {inv['invoice_number']}: ₹{inv['balance']} (Due: {inv['due_date']})")
```

---

## Step 8: Async Usage (For High Performance)

```python
import asyncio
from dotenv import load_dotenv
import os
from cashter_zoho import AsyncZohoBooks

load_dotenv()

async def main():
    zoho = AsyncZohoBooks(
        client_id=os.getenv("ZOHO_CLIENT_ID"),
        client_secret=os.getenv("ZOHO_CLIENT_SECRET"),
        refresh_token=os.getenv("ZOHO_REFRESH_TOKEN"),
        organization_id=os.getenv("ZOHO_ORGANIZATION_ID"),
        region=os.getenv("ZOHO_REGION", "in")
    )

    # Fetch multiple things concurrently
    contacts_task = zoho.contacts.list(per_page=10)
    items_task = zoho.items.list(per_page=10)
    invoices_task = zoho.invoices.list(per_page=10)

    contacts, items, invoices = await asyncio.gather(
        contacts_task, items_task, invoices_task
    )

    print(f"Contacts: {len(contacts.get('contacts', []))}")
    print(f"Items: {len(items.get('items', []))}")
    print(f"Invoices: {len(invoices.get('invoices', []))}")

    await zoho.close()

asyncio.run(main())
```

---

## Troubleshooting

### Error: "Invalid client"
- Verify your `ZOHO_CLIENT_ID` and `ZOHO_CLIENT_SECRET`
- Make sure you're using the correct region

### Error: "Invalid refresh token"
- Refresh tokens can expire if unused for long periods
- Generate a new grant token and exchange it for a fresh refresh token

### Error: "Rate limit exceeded"
- Zoho has API rate limits (varies by plan)
- Implement request queuing for bulk operations
- Use caching for frequently accessed data

### Error: "Organization not found"
- Verify your `ZOHO_ORGANIZATION_ID`
- Make sure your OAuth app has access to the organization

---

## Next Development Steps

1. **Implement Firebase Sync**
   - Create listeners for Firestore changes
   - Sync customers, orders, and payments automatically

2. **Add Pydantic Models**
   - Create type-safe request/response models
   - Add validation for all API inputs

3. **Build Location-wise Tracking**
   - Use Chart of Accounts for location-based reporting
   - Create custom fields for Cashter locations

4. **Add Webhooks**
   - Set up Zoho webhooks for real-time updates
   - Handle invoice payments, customer updates, etc.

5. **Create CLI Tool**
   - Build a command-line interface for common operations
   - Useful for testing and manual operations

---

*Document Version: 1.0*
*Last Updated: December 2024*
