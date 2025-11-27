from django.utils.translation import gettext_lazy as _
"""
ASGI config for lazarit project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/4.2/howto/deployment/asgi/
"""

import os
import django
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from django.core.asgi import get_asgi_application
import chat.routing   # 👈 обязательно создадим файл chat/routing.py

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "lazarit.settings")
django.setup()

# HTTP + WebSocket
application = ProtocolTypeRouter(
    {
        "http": get_asgi_application(),
        "websocket": AuthMiddlewareStack(
            URLRouter(
                chat.routing.websocket_urlpatterns   # 👈 список роутов чата
            )
        ),
    }
)
