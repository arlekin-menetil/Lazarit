from django.db import models
from django.utils import timezone
from orders.models import Order  # твоя модель заказов

from django.utils.translation import gettext_lazy as _
class Transaction(models.Model):
    PROCESS = 'PROCESS'
    PAID = 'PAID'
    FAILED = 'FAILED'
    STATUS_CHOICES = [
        (PROCESS, 'Processing'),
        (PAID, 'Paid'),
        (FAILED, 'Failed'),
    ]

    trans_id = models.CharField(max_length=255, unique=True)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='transactions')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=PROCESS)
    create_time = models.DateTimeField(auto_now_add=True)
    pay_time = models.DateTimeField(null=True, blank=True)

    def mark_paid(self):
        self.status = self.PAID
        self.pay_time = timezone.now()
        self.save()

    def mark_failed(self):
        self.status = self.FAILED
        self.pay_time = timezone.now()
        self.save()

    def __str__(self):
        return f"{self.trans_id} | Order: {self.order.id} | {self.status}"
