from django.utils.translation import gettext_lazy as _
# notifications/utils.py
import json
import logging
import firebase_admin
from firebase_admin import credentials, messaging
from django.conf import settings
from django.db import transaction
from django.core.mail import send_mail

from .models import Notification
from users.models import UserDevice

logger = logging.getLogger(__name__)

# ==============================
# Инициализация Firebase
# ==============================
if not firebase_admin._apps:
    try:
        cred = credentials.Certificate(json.loads(settings.FIREBASE_CREDENTIALS))
        firebase_admin.initialize_app(cred)
        logger.info("Firebase Admin SDK initialized successfully.")
    except Exception as e:
        logger.error(f"Failed to initialize Firebase Admin SDK: {e}")


# ==============================
# Удаление битого токена
# ==============================
def _remove_invalid_token(token: str):
    deleted, _ = UserDevice.objects.filter(fcm_token=token).delete()
    if deleted:
        logger.info(f_('Удалён невалидный FCM токен: {token}'))


# ==============================
# Отправка push уведомлений
# ==============================
@transaction.atomic
def send_push_notification(user, title: str, message: str, data: dict = None, save_to_db: bool = True):
    data = data or {}

    # сохраняем в БД
    notification_obj = None
    if save_to_db:
        notification_obj = Notification.objects.create(
            user=user,
            title=title,
            message=message,
            type=data.get("type", "system"),
            is_read=False
        )

    # получаем все токены пользователя
    tokens = list(UserDevice.objects.filter(user=user).values_list("fcm_token", flat=True))

    if not tokens:
        logger.warning(f_('Нет FCM токенов для пользователя {user.id}'))
        return None

    payload_data = {**{k: str(v) for k, v in data.items()}}
    if notification_obj:
        payload_data["notification_id"] = str(notification_obj.id)

    try:
        if len(tokens) == 1:
            msg = messaging.Message(
                notification=messaging.Notification(title=title, body=message),
                token=tokens[0],
                data=payload_data
            )
            response = messaging.send(msg)
            logger.info(f"Push отправлен пользователю {user.id}: {response}")
            return response
        else:
            msg = messaging.MulticastMessage(
                notification=messaging.Notification(title=title, body=message),
                tokens=tokens,
                data=payload_data
            )
            response = messaging.send_multicast(msg)

            # удаляем битые токены
            for idx, resp in enumerate(response.responses):
                if not resp.success:
                    error = resp.exception
                    if error and hasattr(error, "code") and error.code == "messaging/registration-token-not-registered":
                        _remove_invalid_token(tokens[idx])

            logger.info(
                f"Push отправлен пользователю {user.id}, success: {response.success_count}, failed: {response.failure_count}"
            )
            return response

    except Exception as e:
        logger.error(f_('Ошибка при отправке push пользователю {user.id}: {e}'))
        return None


# ==============================
# Отправка email уведомлений
# ==============================
@transaction.atomic
def send_email_notification(user, subject: str, message: str, save_to_db: bool = True):
    if save_to_db:
        Notification.objects.create(
            user=user,
            title=subject,
            message=message,
            type="system",
            is_read=False
        )

    if not user.email:
        logger.warning(f_('Нет email для пользователя {user.id}'))
        return None

    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [user.email],
            fail_silently=False
        )
        logger.info(f"Email отправлен пользователю {user.id}")
        return True
    except Exception as e:
        logger.error(f_('Ошибка при отправке email пользователю {user.id}: {e}'))
        return False


# ==============================
# Комбинированная отправка уведомлений
# ==============================
def notify_user(user, title: str, message: str, data: dict = None, save_to_db: bool = True):
    """Push + Email уведомление"""
    send_push_notification(user, title, message, data=data, save_to_db=save_to_db)
    send_email_notification(user, title, message, save_to_db=save_to_db)