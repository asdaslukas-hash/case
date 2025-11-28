import pytest
from decimal import Decimal
from transactions.models import Transaction
from transactions.services import aggregate_transactions


@pytest.fixture
def aggregation_data(db):
    Transaction.objects.bulk_create([
        Transaction(transaction_type="invoice", transaction_number="1", amount=Decimal("100"), status="paid", year=2024),
        Transaction(transaction_type="invoice", transaction_number="2", amount=Decimal("200"), status="unpaid", year=2024),
        Transaction(transaction_type="bill", transaction_number="3", amount=Decimal("50"), status="paid", year=2024),
        Transaction(transaction_type="bill", transaction_number="4", amount=Decimal("75"), status="paid", year=2023),
    ])


@pytest.mark.django_db
class TestAggregateTransactions:
    def test_single_column_field(self, aggregation_data):
        result = aggregate_transactions("transaction_type", ["status"])
        assert set(result["rows"]) == {"invoice", "bill"}
        assert "paid" in result["columns"]
        assert result["data"]["invoice"]["paid"] == "100.00"
        assert result["data"]["invoice"]["unpaid"] == "200.00"

    def test_multiple_column_fields(self, aggregation_data):
        result = aggregate_transactions("transaction_type", ["year", "status"])
        assert "2024|paid" in result["columns"]
        assert result["data"]["invoice"]["2024|paid"] == "100.00"

    def test_column_totals(self, aggregation_data):
        result = aggregate_transactions("transaction_type", ["status"])
        assert result["column_totals"]["paid"] == "225.00"

    def test_grand_total(self, aggregation_data):
        result = aggregate_transactions("transaction_type", ["status"])
        assert result["grand_total"] == "425.00"

    def test_invalid_field_raises(self, aggregation_data):
        with pytest.raises(ValueError):
            aggregate_transactions("invalid_field", ["status"])

    def test_duplicate_field_raises(self, aggregation_data):
        with pytest.raises(ValueError):
            aggregate_transactions("status", ["status"])

