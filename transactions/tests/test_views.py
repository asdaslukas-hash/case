import pytest
from decimal import Decimal
from django.urls import reverse
from rest_framework.test import APIClient
from transactions.models import Transaction


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def sample_transactions(db):
    return [
        Transaction.objects.create(
            transaction_type="invoice", transaction_number="1", amount=Decimal("100"), status="paid", year=2024
        ),
        Transaction.objects.create(
            transaction_type="bill", transaction_number="2", amount=Decimal("200"), status="unpaid", year=2024
        ),
        Transaction.objects.create(
            transaction_type="invoice", transaction_number="3", amount=Decimal("300"), status="paid", year=2023
        ),
    ]


@pytest.mark.django_db
class TestTransactionListView:
    def test_list_returns_all_transactions(self, api_client, sample_transactions):
        response = api_client.get(reverse("transaction-list"))
        assert response.status_code == 200
        assert len(response.json()) == 3

    def test_filter_by_status(self, api_client, sample_transactions):
        response = api_client.get(reverse("transaction-list"), {"status": "paid"})
        assert response.status_code == 200
        assert len(response.json()) == 2

    def test_filter_by_year(self, api_client, sample_transactions):
        response = api_client.get(reverse("transaction-list"), {"year": 2024})
        assert len(response.json()) == 2

    def test_combined_filters(self, api_client, sample_transactions):
        response = api_client.get(reverse("transaction-list"), {"status": "paid", "year": 2024})
        assert len(response.json()) == 1


@pytest.mark.django_db
class TestAggregationView:
    def test_aggregation_success(self, api_client, sample_transactions):
        response = api_client.get(
            reverse("transaction-aggregate"),
            {"row_field": "transaction_type", "column_fields": ["status"]},
        )
        assert response.status_code == 200
        assert "data" in response.json()
        assert "column_totals" in response.json()

    def test_missing_params_returns_400(self, api_client):
        response = api_client.get(reverse("transaction-aggregate"))
        assert response.status_code == 400

    def test_invalid_field_returns_400(self, api_client, sample_transactions):
        response = api_client.get(
            reverse("transaction-aggregate"),
            {"row_field": "invalid", "column_fields": ["status"]},
        )
        assert response.status_code == 400

