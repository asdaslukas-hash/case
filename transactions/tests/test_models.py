import pytest
from decimal import Decimal
from transactions.models import Transaction


@pytest.mark.django_db
class TestTransactionModel:
    def test_create_transaction(self):
        txn = Transaction.objects.create(
            transaction_type="invoice",
            transaction_number="INV-001",
            amount=Decimal("100.50"),
            status="paid",
            year=2024,
        )
        assert txn.pk is not None
        assert txn.amount == Decimal("100.50")

    def test_negative_amount_allowed(self):
        txn = Transaction.objects.create(
            transaction_type="bill",
            transaction_number="B-001",
            amount=Decimal("-220.00"),
            status="paid",
            year=2023,
        )
        assert txn.amount == Decimal("-220.00")

