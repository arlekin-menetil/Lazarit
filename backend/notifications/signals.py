# notifications/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils.translation import gettext_lazy as _
from shop.models import Product
from orders.models import Order, OrderStatusLog
from .models import ProductSubscription, Notification
from .utils import send_push_notification


@receiver(post_save, sender=Product)
def notify_subscribers_on_restock(sender, instance, **kwargs):
    """Когда товар появился в наличии → уведомляем подписчиков."""
    if instance.stock > 0:
        subs = ProductSubscription.objects.filter(product=instance)
        for sub in subs:
            Notification.objects.create(
                user=sub.user,
                title=_("%(name)s снова в наличии!") % {"name": instance.name},
                message=_("Товар %(name)s доступен для заказа.") % {"name": instance.name},
                type="product",
            )
            send_push_notification(
                user=sub.user,
                title=_("%(name)s снова в наличии!") % {"name": instance.name},
                message=_("Вы можете заказать товар прямо сейчас."),
            )
        subs.delete()


@receiver(post_save, sender=Order)
def notify_user_on_order_status_change(sender, instance, created, **kwargs):
    """Когда заказ создаётся или обновляется → уведомляем пользователя."""
    if created:
        # Новый заказ
        Notification.objects.create(
            user=instance.customer,
            title=_("Заказ создан"),
            message=_("Ваш заказ №%(id)s оформлен и ожидает оплаты.") % {"id": instance.id},
            type="order",
        )
        send_push_notification(
            user=instance.customer,
            title=_("Заказ создан"),
            message=_("Ваш заказ №%(id)s успешно оформлен!") % {"id": instance.id},
        )
    else:
        # Изменение статуса
        last_log = (
            OrderStatusLog.objects.filter(order=instance)
            .order_by("-created_at")
            .first()
        )
        status_msg = dict(Order.STATUS_CHOICES).get(instance.status, instance.status)

        Notification.objects.create(
            user=instance.customer,
            title=_("Статус заказа обновлён"),
            message=_("Ваш заказ №%(id)s: %(status)s")
            % {"id": instance.id, "status": status_msg},
            type="order",
        )
        send_push_notification(
            user=instance.customer,
            title=_("Статус заказа обновлён"),
            message=_("Ваш заказ №%(id)s: %(status)s")
            % {"id": instance.id, "status": status_msg},
        )
