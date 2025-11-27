from django.utils.translation import gettext_lazy as _
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
from django.shortcuts import get_object_or_404
import requests
from orders.models import Order
from .models import Transaction
from .config import URL, AUTHORIZATION_PAY

class PaymePaymentView(APIView):
    """
    Обработка оплаты через Payme.
    Параметры POST: order_id, token
    """
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        order_id = request.data.get('order_id')
        token = request.data.get('token')

        order = get_object_or_404(Order, id=order_id)

        transaction = Transaction.objects.create(
            trans_id=f"temp_{order.id}_{timezone.now().timestamp()}",
            order=order,
            amount=order.total_amount,
        )

        # Создание чека
        create_data = {
            "id": order.id,
            "method": "receipts.create",
            "params": {
                "amount": int(order.total_amount * 100),
                "account": {"order_id": order.id}
            }
        }
        response = requests.post(URL, json=create_data, headers=AUTHORIZATION_PAY)
        result = response.json()

        if 'error' in result:
            transaction.mark_failed()
            return Response(result, status=400)

        trans_id = result['result']['receipt']['_id']
        transaction.trans_id = trans_id
        transaction.save()

        # Оплата чека
        pay_data = {
            "method": "receipts.pay",
            "params": {"id": trans_id, "token": token}
        }
        pay_response = requests.post(URL, json=pay_data, headers=AUTHORIZATION_PAY)
        pay_result = pay_response.json()

        if 'error' in pay_result:
            transaction.mark_failed()
            return Response(pay_result, status=400)

        transaction.mark_paid()
        order.status = Order.PAID
        order.save()

        return Response(pay_result)
