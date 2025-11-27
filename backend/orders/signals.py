from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver
from django.conf import settings
from django.contrib.auth import get_user_model
from .models import Order, OrderStatusLog
from notifications.tasks import send_email_task, send_push_task
from users.models import CustomUser
from chat.models import ChatRoom, ChatParticipant
from django.utils.translation import gettext_lazy as _

User = get_user_model()


@receiver(pre_save, sender=Order)
def log_order_status_change(sender, instance, **kwargs):
    """Логирование изменения статуса заказа."""
    if not instance.pk:
        return
    try:
        previous = Order.objects.get(pk=instance.pk)
        if previous.status != instance.status:
            OrderStatusLog.objects.create(
                order=instance,
                old_status=previous.status,
                new_status=instance.status,
                changed_by=getattr(instance, "_changed_by", None)
            )
    except Order.DoesNotExist:
        pass


@receiver(post_save, sender=Order)
def send_order_notifications(sender, instance, created, **kwargs):
    """Отправка уведомлений (email, push) клиенту и курьерам + создание чата."""
    recipient_email = getattr(instance.customer, "email", None)

    # ----------------------
    # 1️⃣ Email клиенту
    # ----------------------
    if created:
        subject = _("Ваш заказ №{id} создан").format(id=instance.id)
        message = _("Спасибо за заказ! Статус: {status}").format(status=instance.status)
    else:
        subject = _("Статус заказа №{id} обновлён").format(id=instance.id)
        message = _("Статус вашего заказа изменён на: {status}").format(status=instance.status)

    if recipient_email:
        send_email_task.delay(
            subject=subject,
            message=message,
            recipient_list=[recipient_email]
        )

    # ----------------------
    # 2️⃣ Push клиенту
    # ----------------------
    send_push_task.delay(
        user_id=instance.customer.id,
        title=_("Обновление заказа"),
        body=message,
        data={"order_id": str(instance.id), "status": instance.status}
    )

    # ----------------------
    # 3️⃣ Push курьерам
    # ----------------------
    if instance.status in ["paid", "shipped"]:
        couriers = CustomUser.objects.filter(is_courier=True, fcm_token__isnull=False)
        for courier in couriers:
            send_push_task.delay(
                user_id=courier.id,
                title=_("Новый заказ"),
                body=_("Заказ №{id} теперь {status}.").format(id=instance.id, status=instance.status),
                data={"order_id": str(instance.id), "status": instance.status}
            )

    # ----------------------
    # 4️⃣ Маркетинговое письмо
    # ----------------------
    if instance.status == "delivered" and recipient_email:
        marketing_subject = _("Спасибо за покупку! Специальная скидка для вас")
        marketing_message = (
            _("Ваш заказ №{id} доставлен. Сделайте следующий заказ с 10% скидкой! Ваш промокод: NEXT10")
            .format(id=instance.id)
        )
        send_email_task.delay(
            subject=marketing_subject,
            message=marketing_message,
            recipient_list=[recipient_email]
        )

    # ----------------------
    # 5️⃣ Автоматическое создание чата
    # ----------------------
    if created:
        room = ChatRoom.objects.create(order=instance)

        # добавляем клиента
        if instance.customer:
            ChatParticipant.objects.create(room=room, user=instance.customer)

        # добавляем курьера (если назначен)
        if instance.courier:
            ChatParticipant.objects.create(room=room, user=instance.courier)

        # добавляем администраторов
        admins = User.objects.filter(is_superuser=True)
        for admin in admins:
            ChatParticipant.objects.create(room=room, user=admin)
