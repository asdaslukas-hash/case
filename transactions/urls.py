from django.urls import path
from .views import TransactionListView, AggregationView

urlpatterns = [
    path("transactions/", TransactionListView.as_view(), name="transaction-list"),
    path("transactions/aggregate/", AggregationView.as_view(), name="transaction-aggregate"),
]
