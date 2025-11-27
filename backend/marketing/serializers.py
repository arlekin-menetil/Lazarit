from rest_framework import serializers
from marketing.models import Campaign, Segment, MessageTemplate, CampaignLog
from users.models import CustomUser
from django.utils.translation import gettext_lazy as _


class UserShortSerializer(serializers.ModelSerializer):
    """Короткий сериализатор для отображения основных данных пользователя."""

    class Meta:
        model = CustomUser
        fields = ["id", "username", "email"]


class SegmentSerializer(serializers.ModelSerializer):
    """Сериализатор сегментов пользователей."""
    users = UserShortSerializer(many=True, read_only=True)

    class Meta:
        model = Segment
        fields = [
            "id",
            "name",
            "users",
            "min_orders",
            "registered_after",
            "last_active_days",
        ]


class MessageTemplateSerializer(serializers.ModelSerializer):
    """Сериализатор шаблонов сообщений."""
    class Meta:
        model = MessageTemplate
        fields = [
            "id",
            "campaign",
            "title",
            "body",
            "message_type",
            "created_at",
        ]


class CampaignSerializer(serializers.ModelSerializer):
    """Сериализатор маркетинговых кампаний."""
    messages = MessageTemplateSerializer(many=True, read_only=True)
    segments = SegmentSerializer(many=True, read_only=True)

    class Meta:
        model = Campaign
        fields = [
            "id",
            "name",
            "description",
            "start_at",
            "end_at",
            "active",
            "segments",
            "messages",
        ]


class CampaignLogSerializer(serializers.ModelSerializer):
    """Сериализатор логов рассылок кампаний."""
    user = UserShortSerializer(read_only=True)

    class Meta:
        model = CampaignLog
        fields = [
            "id",
            "campaign",
            "user",
            "message_type",
            "status",
            "sent_at",
            "error_message",
        ]
