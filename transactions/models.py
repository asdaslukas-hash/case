from django.db import models


class Transaction(models.Model):
    class TransactionType(models.TextChoices):
        INVOICE = "invoice"
        BILL = "bill"
        DIRECT_EXPENSE = "direct_expense"

    class Status(models.TextChoices):
        PAID = "paid"
        UNPAID = "unpaid"
        PARTIALLY_PAID = "partially_paid"

    transaction_type = models.CharField(max_length=20, choices=TransactionType.choices)
    transaction_number = models.CharField(max_length=50)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=20, choices=Status.choices)
    year = models.PositiveSmallIntegerField()

    class Meta:
        indexes = [
            models.Index(fields=["transaction_type"]),
            models.Index(fields=["status"]),
            models.Index(fields=["year"]),
        ]

