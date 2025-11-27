from django.utils.translation import gettext_lazy as _
# marketing/services.py
from django.db import models
from django.core.mail import send_mail
from users.models import CustomUser
from orders.models import Order
from django.utils import timezone
from datetime import timedelta
from .models import Segment, CampaignLog


def get_active_users(last_days=30):
    """
    since = timezone.now() - timedelta(days=last_days)
    user_ids = Order.objects.filter(
        created_at__gte=since
    ).values_list('customer_id', flat=True).distinct()  # ⚡ исправил на customer_id
    return CustomUser.objects.filter(id__in=user_ids)


def get_registered_after(date):
    """
    return CustomUser.objects.filter(date_joined__date__gte=date)


def get_users_with_min_orders(min_orders=1):
    """
    return CustomUser.objects.annotate(order_count=models.Count('orders')).filter(order_count__gte=min_orders)


def get_users_for_segment(segment: Segment):
    """
    qs = CustomUser.objects.all()

    # фильтр по числу заказов
    if segment.min_orders > 0:
        qs = qs.annotate(order_count=models.Count('orders')).filter(order_count__gte=segment.min_orders)

    # фильтр по дате регистрации
    if segment.registered_after:
        qs = qs.filter(date_joined__date__gte=segment.registered_after)

    # фильтр по активности
    if segment.last_active_days:
        since = timezone.now() - timedelta(days=segment.last_active_days)
        qs = qs.filter(last_login__gte=since)

    return qs.distinct()


def send_message(user, template):
    """
    Отправляем сообщение (email / push / sms)
    """
    if template.message_type == "email":
        send_mail(
            subject=template.title,
            message=template.body,
            from_email="noreply@yourdomain.com",
            recipient_list=[user.email],
            fail_silently=False,
        )
    elif template.message_type == "push":
        if user.fcm_token:
            from firebase_admin import messaging
            message = messaging.Message(
                notification=messaging.Notification(
                    title=template.title,
                    body=template.body,
                ),
                token=user.fcm_token,
            )
            messaging.send(message)
        else:
            raise Exception("FCM токен отсутствует у пользователя")
    elif template.message_type == "sms":
        # Здесь можно подключить SMS-шлюз (Twilio, etc.)
        print(f"SMS -> {user.phone_number}: {template.title}")


def run_campaign(campaign):
    """
    for template in campaign.messages.all():
        for segment in campaign.segments.all():
            users = get_users_for_segment(segment)

            for user in users:
                log = CampaignLog.objects.create(
                    campaign=campaign,
                    user=user,
                    message_type=template.message_type,
                    status="pending"
                )

                try:
                    send_message(user, template)
                    log.status = "sent"
                    log.sent_at = timezone.now()
                except Exception as e:
                    log.status = "failed"
                    log.error_message = str(e)

                log.save()