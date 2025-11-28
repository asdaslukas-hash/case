from decimal import Decimal
from django.db.models import Sum
from django.db.models.functions import Coalesce
from .models import Transaction

GROUPABLE_FIELDS = {"transaction_type", "status", "year"}


def aggregate_transactions(row_field: str, column_fields: list[str]) -> dict:
    all_fields = {row_field} | set(column_fields)
    if not all_fields.issubset(GROUPABLE_FIELDS):
        raise ValueError(f"Invalid fields. Allowed: {GROUPABLE_FIELDS}")
    if row_field in column_fields:
        raise ValueError("Row field cannot be in column fields")

    queryset = Transaction.objects.values(row_field, *column_fields).annotate(
        total=Coalesce(Sum("amount"), Decimal("0"))
    )

    rows = sorted(set(str(row[row_field]) for row in queryset))

    def column_key(row):
        return "|".join(str(row[f]) for f in column_fields)

    columns = sorted(set(column_key(row) for row in queryset))

    data = {}
    for row in queryset:
        row_key = str(row[row_field])
        col_key = column_key(row)
        data.setdefault(row_key, {})[col_key] = str(row["total"])

    column_totals = {}
    for col in columns:
        total = sum(Decimal(data.get(r, {}).get(col, "0")) for r in rows)
        column_totals[col] = str(total)

    row_totals = {}
    for r in rows:
        total = sum(Decimal(data.get(r, {}).get(c, "0")) for c in columns)
        row_totals[r] = str(total)

    grand_total = str(sum(Decimal(v) for v in column_totals.values()))

    return {
        "row_field": row_field,
        "column_fields": column_fields,
        "rows": rows,
        "columns": columns,
        "data": data,
        "column_totals": column_totals,
        "row_totals": row_totals,
        "grand_total": grand_total,
    }

