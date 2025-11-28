from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Transaction
from .serializers import TransactionSerializer
from .services import aggregate_transactions


class TransactionListView(generics.ListAPIView):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["transaction_type", "status", "year"]


class AggregationView(APIView):
    def get(self, request):
        row_field = request.query_params.get("row_field")
        column_fields = request.query_params.getlist("column_fields")

        if not row_field or not column_fields:
            return Response(
                {"error": "row_field and column_fields are required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            result = aggregate_transactions(row_field, column_fields)
            return Response(result)
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

