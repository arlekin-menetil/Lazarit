from django.utils.translation import gettext_lazy as _
# notifications/tasks.py
import logging
from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings

from .utils import send_push_notification
from users.models import CustomUser

logger = logging.getLogger(__name__)


# ==============================
# Email уведомления (Celery)
# ==============================
@shared_task
def send_email_task(subject: str, message: str, recipient_list: list, html_message: str = None):
    """
    Асинхронная отправка email через Celery.
    """
    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=recipient_list,
            fail_silently=False,
            html_message=html_message
        )
        logger.info(f"✅ Email успешно отправлен: {subject} -> {recipient_list}")
        return True
    except Exception as e:
        logger.error(f"❌ Ошибка отправки email: {subject} -> {recipient_list}: {e}")
        return False


# ==============================
# Push уведомления (Celery)
# ==============================
@shared_task
def send_push_task(user_id: int, title: str, body: str, data: dict = None):
    """
    Асинхронная отправка push уведомления через Firebase.
    """
    try:
        user = CustomUser.objects.get(id=user_id)
        send_push_notification(user, title, body, data=data)
        logger.info(f"✅ Push успешно отправлен пользователю {user_id}: {title}")
        return True
    except CustomUser.DoesNotExist:
        logger.error(f"❌ Пользователь {user_id} не найден для push уведомления")
        return False
    except Exception as e:
        logger.error(f"❌ Ошибка отправки push пользователю {user_id}: {e}")
        return False
