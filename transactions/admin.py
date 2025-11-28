from django.contrib import admin
from .models import Transaction


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ["id", "transaction_type", "transaction_number", "amount", "status", "year"]
    list_filter = ["transaction_type", "status", "year"]
    search_fields = ["transaction_number"]
    ordering = ["-id"]
    list_per_page = 25

    def get_queryset(self, request):
        return super().get_queryset(request).defer()

