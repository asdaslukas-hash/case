# Transaction Reporting API

Django REST API for transaction analytics.

## Prerequisites

- Python 3.12+
- PostgreSQL 15+
- uv (package manager)

## Setup

1. Install dependencies:
```bash
uv sync
```

2. Create database (choose one method):

**Option A - Using psql:**
```bash
psql -U postgres -c "CREATE DATABASE case;"
```

**Option B - Using PostgreSQL CLI tools (if in PATH):**
```bash
# macOS with Homebrew:
/opt/homebrew/opt/postgresql@15/bin/createdb case

# Or if already in PATH:
createdb case
```

**Option C - Using pgAdmin or any PostgreSQL GUI**

3. Apply migrations:
```bash
uv run python manage.py migrate
```

4. Seed sample data:
```bash
uv run python manage.py seed_transactions
```

5. Create admin user (optional):
```bash
uv run python manage.py create_dev_superuser
```

6. Run server:
```bash
uv run python manage.py runserver
```

## Django Admin

Access at http://localhost:8000/admin/

Credentials: `admin` / `admin` (after running `create_dev_superuser`)

## API Endpoints

### GET /api/transactions/

Returns all transactions. Supports filtering via query params:

- `transaction_type`: invoice, bill, direct_expense
- `status`: paid, unpaid, partially_paid
- `year`: integer

Example:
```
GET /api/transactions/?status=paid&year=2024
```

### GET /api/transactions/aggregate/

Returns pivot-table aggregated data.

Query parameters:
- `row_field` (required): Field for row grouping
- `column_fields` (required, repeatable): Fields for column grouping

Example:
```
GET /api/transactions/aggregate/?row_field=transaction_type&column_fields=year&column_fields=status
```

Response structure:
```json
{
  "row_field": "transaction_type",
  "column_fields": ["year", "status"],
  "rows": ["bill", "direct_expense", "invoice"],
  "columns": ["2023|paid", "2023|partially_paid", ...],
  "data": {
    "invoice": {"2024|paid": "830.00", ...}
  },
  "column_totals": {"2024|paid": "1150.00", ...},
  "row_totals": {"invoice": "2821.40", ...},
  "grand_total": "5100.06"
}
```

## Testing

```bash
uv run pytest
```

## Trade-offs and Future Improvements

- Pagination not implemented (would add for larger datasets)
- No authentication (would add token-based auth for production)
- Aggregation happens in Python after DB query (could push more logic to SQL for scale)
