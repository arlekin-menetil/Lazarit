from django.utils.translation import gettext_lazy as _
# chat/urls.py
from django.urls import path
from .views import ChatRoomListView, ChatMessageListView, ChatMessageCreateView

urlpatterns = [
    path("rooms/", ChatRoomListView.as_view(), name="chat_rooms"),
    path("rooms/<int:room_id>/messages/", ChatMessageListView.as_view(), name="chat_messages"),
    path("rooms/<int:room_id>/messages/send/", ChatMessageCreateView.as_view(), name="chat_send"),
]
