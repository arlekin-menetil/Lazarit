from django.utils.translation import gettext_lazy as _
# notifications/serializers.py
from rest_framework import serializers
from .models import Notification


class NotificationSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format="%d.%m.%Y %H:%M", read_only=True)

    class Meta:
        model = Notification
        fields = [
            "id",
            "title",
            "message",
            "type",       # <— чтобы фронт понимал тип уведомления
            "is_read",
            "created_at",
        ]
