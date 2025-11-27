from django.utils.translation import gettext_lazy as _
# chat/views.py
from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from .models import ChatRoom, ChatMessage, ChatParticipant
from .serializers import ChatRoomSerializer, ChatMessageSerializer
from notifications.utils import send_push_notification

# Получить все комнаты пользователя
class ChatRoomListView(generics.ListAPIView):
    serializer_class = ChatRoomSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ChatRoom.objects.filter(participants__user=self.request.user)


# Сообщения в комнате
class ChatMessageListView(generics.ListAPIView):
    serializer_class = ChatMessageSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        room_id = self.kwargs["room_id"]
        return ChatMessage.objects.filter(room_id=room_id)


# Отправить сообщение
class ChatMessageCreateView(generics.CreateAPIView):
    serializer_class = ChatMessageSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        room_id = self.kwargs["room_id"]
        message = serializer.save(sender=self.request.user, room_id=room_id)

        # отправляем пуши всем участникам кроме отправителя
        participants = ChatParticipant.objects.filter(room_id=room_id).exclude(user=self.request.user)
        for participant in participants:
            send_push_notification(participant.user, _('Новое сообщение'), message.text)