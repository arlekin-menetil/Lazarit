from django.utils.translation import gettext_lazy as _
# orders/views.py
# orders/views.py
from rest_framework import generics, permissions, serializers
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db import transaction
from django.http import HttpResponse
from .models import Cart, CartItem, Order, OrderItem, OrderStatusLog
from .serializers import CartItemSerializer, OrderSerializer, OrderStatusLogSerializer
from notifications.utils import send_push_notification
from users.models import CustomUser
import csv

# =========================
#  Назначение курьера
# =========================
class AssignCourierView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, pk):
        order = Order.objects.filter(pk=pk).first()
        if not order:
            return Response({"error": _('Заказ не найден')}, status=404)

        if order.status in ['canceled', 'delivered']:
            return Response({"error": f_('Нельзя назначить курьера на заказ со статусом {order.status}')},
                            status=400)

        courier_id = request.data.get("courier_id")
        if not courier_id:
            return Response({"error": _('Не указан курьер')}, status=400)

        try:
            courier = CustomUser.objects.get(pk=courier_id, is_courier=True)
        except CustomUser.DoesNotExist:
            return Response({"error": _('Курьер не найден')}, status=404)

        order.assign_courier(courier, assigned_by=request.user)
        serializer = OrderSerializer(order)
        return Response(serializer.data)


# =========================
#  Массовые уведомления курьерам
# =========================
class SendPushToCouriersView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request):
        message = request.data.get("message")
        title = request.data.get("title", _('Уведомление для курьеров'))

        if not message:
            return Response({"error": _('Сообщение не указано')}, status=400)

        couriers = CustomUser.objects.filter(is_courier=True)
        for courier in couriers:
            send_push_notification(courier, title=title, message=message)

        return Response({"success": f_('Отправлено уведомление {couriers.count()} курьерам')})


# =========================
#  КОРЗИНА
# =========================
class CartItemListCreateView(generics.ListCreateAPIView):
    serializer_class = CartItemSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        cart, _ = Cart.objects.get_or_create(user=self.request.user)
        return cart.items.select_related('product').all()

    def perform_create(self, serializer):
        cart, _ = Cart.objects.get_or_create(user=self.request.user)
        product = serializer.validated_data['product']
        quantity = serializer.validated_data.get('quantity', 1)

        item, created = CartItem.objects.get_or_create(cart=cart, product=product)
        if not created:
            item.quantity += quantity
            item.save()
            raise serializers.ValidationError(_('Количество товара обновлено в корзине'))
        serializer.save(cart=cart)


class CartItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = CartItemSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        cart, _ = Cart.objects.get_or_create(user=self.request.user)
        return cart.items.select_related('product').all()


# =========================
#  ЗАКАЗЫ
# =========================
class OrderListCreateView(generics.ListCreateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff or user.is_courier:
            return Order.objects.prefetch_related('items__product').all()
        return Order.objects.prefetch_related('items__product').filter(customer=user)

    @transaction.atomic
    def perform_create(self, serializer):
        user = self.request.user
        if user.is_courier or user.is_staff:
            raise serializers.ValidationError(_('Только клиент может создавать заказ.'))

        cart, _ = Cart.objects.get_or_create(user=user)
        items = cart.items.all()
        if not items.exists():
            raise serializers.ValidationError(_('Нельзя создать заказ: корзина пуста.'))

        order = serializer.save(customer=user)

        order_items = [
            OrderItem(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.discount_price or item.product.price
            ) for item in items
        ]
        OrderItem.objects.bulk_create(order_items)
        order.update_total_price()
        items.delete()


class OrderDetailView(generics.RetrieveAPIView):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff or user.is_courier:
            return Order.objects.prefetch_related('items__product').all()
        return Order.objects.prefetch_related('items__product').filter(customer=user)


# =========================
#  Изменение статуса
# =========================
class OrderUpdateStatusView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        order = Order.objects.filter(pk=pk).first()
        if not order:
            return Response({"error": _('Заказ не найден')}, status=404)

        new_status = request.data.get("status")
        user = request.user
        valid_statuses = dict(Order.STATUS_CHOICES).keys()

        if new_status not in valid_statuses:
            return Response({"error": _('Некорректный статус заказа')}, status=400)
        if order.status in ['canceled', 'delivered']:
            return Response({"error": f_('Статус {order.status} нельзя менять')}, status=400)

        # Проверка прав
        if user.is_courier and new_status not in ['shipped', 'delivered']:
            return Response({"error": "Курьер может изменить только на 'shipped' или 'delivered'"}, status=403)
        elif not user.is_staff and not user.is_courier:
            if new_status == 'canceled' and order.status in ['pending', 'paid']:
                pass
            elif new_status != order.status:
                return Response({"error": "Клиент может изменить только статус 'canceled'"}, status=403)

        # Проверка последовательности
        status_sequence = ['pending', 'paid', 'assigned', 'shipped', 'delivered']
        if status_sequence.index(new_status) < status_sequence.index(order.status):
            return Response({"error": _('Нельзя возвращать статус назад')}, status=400)

        old_status = order.status
        with transaction.atomic():
            order.status = new_status
            order.save(update_fields=['status'])

            # Лог
            OrderStatusLog.objects.create(
                order=order,
                old_status=old_status,
                new_status=new_status,
                changed_by=user
            )

            # Push уведомление курьеру
            if order.courier:
                send_push_notification(
                    order.courier,
                    title=f_('Обновлен статус заказа #{order.id}'),
                    message=f_('Статус изменён с {old_status} на {new_status}')
                )

        serializer = OrderSerializer(order)
        return Response(serializer.data)


# =========================
#  История статусов
# =========================
class OrderStatusLogListView(generics.ListAPIView):
    serializer_class = OrderStatusLogSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        order_id = self.kwargs['pk']
        user = self.request.user
        if user.is_staff or user.is_courier:
            return OrderStatusLog.objects.filter(order_id=order_id).order_by('-created_at')
        return OrderStatusLog.objects.filter(order_id=order_id, order__customer=user).order_by('-created_at')


# =========================
#  Экспорт заказов (CSV)
# =========================
class OrderExportView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="orders.csv"'

        writer = csv.writer(response)
        writer.writerow(['ID', _('Клиент'), _('Статус'), _('Дата'), _('Общая сумма')])

        orders = Order.objects.all().prefetch_related('items__product')
        for order in orders:
            writer.writerow([order.id, order.customer.username, order.status, order.created_at, order.total_price])

        return response


# =========================
#  Удаление заказа пользователем
# =========================
class OrderDeleteView(generics.DestroyAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Order.objects.filter(customer=user, status__in=['pending', 'paid'])