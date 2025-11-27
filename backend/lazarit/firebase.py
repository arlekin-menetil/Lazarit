from django.utils.translation import gettext_lazy as _
# lazarit/firebase.py
import os
import firebase_admin
from firebase_admin import credentials, messaging
from django.conf import settings


def init_firebase():
    """
    if not firebase_admin._apps:
        if settings.FIREBASE_CREDENTIALS and os.path.isfile(settings.FIREBASE_CREDENTIALS):
            cred = credentials.Certificate(settings.FIREBASE_CREDENTIALS)
            firebase_admin.initialize_app(cred)
            print(f"✅ Firebase успешно инициализирован ({settings.FIREBASE_CREDENTIALS})")
        else:
            print(f"❌ FIREBASE_CREDENTIALS не найден: {settings.FIREBASE_CREDENTIALS}")


def send_push_notification(token: str, title: str, body: str, data: dict = None):
    """
    if not firebase_admin._apps:
        init_firebase()

    message = messaging.Message(
        notification=messaging.Notification(title=title, body=body),
        data=data or {},
        token=token,
    )
    response = messaging.send(message)
    return response