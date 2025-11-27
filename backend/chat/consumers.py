from django.utils.translation import gettext_lazy as _
import json
from channels.generic.websocket import AsyncWebsocketConsumer
from .models import ChatMessage, ChatRoom
from django.contrib.auth import get_user_model

User = get_user_model()


class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_id = self.scope["url_route"]["kwargs"]["room_id"]
        self.room_group_name = f"chat_{self.room_id}"

        # Подключаемся к группе
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()

    async def disconnect(self, close_code):
        # Отключаемся от группы
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        """
        Получаем сообщение от клиента и пересылаем его всем в комнате.
        """
        data = json.loads(text_data)
        sender_id = data.get("sender")
        message = data.get("message")
        file_url = data.get("file")  # сюда можно передавать ссылку на файл (загрузку делаем через API)

        sender = await User.objects.aget(id=sender_id)
        room = await ChatRoom.objects.aget(id=self.room_id)

        # Сохраняем сообщение в БД
        msg = await ChatMessage.objects.acreate(
            room=room,
            sender=sender,
            message=message,
            file=file_url if file_url else None
        )

        # Отправляем всем в комнате
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                "type": "chat_message",
                "message": msg.message,
                "file": msg.file.url if msg.file else None,
                "sender": sender.username,
                "timestamp": str(msg.timestamp),
            }
        )

    async def chat_message(self, event):
        """
        Отправка клиенту
        """
        await self.send(text_data=json.dumps({
            "message": event["message"],
            "file": event["file"],
            "sender": event["sender"],
            "timestamp": event["timestamp"],
        }))
