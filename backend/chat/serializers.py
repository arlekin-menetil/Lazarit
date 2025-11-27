from django.utils.translation import gettext_lazy as _
# chat/serializers.py
from rest_framework import serializers
from .models import ChatRoom, ChatMessage, ChatParticipant

class ChatMessageSerializer(serializers.ModelSerializer):
    sender_name = serializers.CharField(source="sender.username", read_only=True)

    class Meta:
        model = ChatMessage
        fields = ["id", "room", "sender", "sender_name", "text", "created_at", "read"]
        read_only_fields = ["id", "created_at", "sender_name"]


class ChatRoomSerializer(serializers.ModelSerializer):
    last_message = serializers.SerializerMethodField()

    class Meta:
        model = ChatRoom
        fields = ["id", "order", "created_at", "last_message"]

    def get_last_message(self, obj):
        msg = obj.messages.last()
        return ChatMessageSerializer(msg).data if msg else None
