from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _


class ChatRoom(models.Model):
    """
    Комната для общения (например, клиент-курьер, клиент-админ).
    """
    name = models.CharField(max_length=255, blank=True, null=True, verbose_name=_("Название комнаты"))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_("Дата создания"))

    class Meta:
        verbose_name = _("Чат-комната")
        verbose_name_plural = _("Чат-комнаты")

    def __str__(self):
        return self.name or f"Room {self.id}"


class ChatParticipant(models.Model):
    """
    Участник чата с ролью (клиент, курьер, техподдержка и т.д.).
    """
    ROLE_CHOICES = [
        ("client", _("Клиент")),
        ("courier", _("Курьер")),
        ("support", _("Техподдержка")),
        ("admin", _("Админ")),
    ]

    room = models.ForeignKey(ChatRoom, on_delete=models.CASCADE, related_name="participants", verbose_name=_("Комната"))
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name=_("Пользователь"))
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="client", verbose_name=_("Роль"))
    joined_at = models.DateTimeField(auto_now_add=True, verbose_name=_("Дата присоединения"))

    class Meta:
        unique_together = ("room", "user")
        verbose_name = _("Участник чата")
        verbose_name_plural = _("Участники чатов")

    def __str__(self):
        return f"{self.user.username} ({self.role}) в {self.room}"


class ChatMessage(models.Model):
    """
    Сообщения в чате.
    """
    room = models.ForeignKey(ChatRoom, on_delete=models.CASCADE, related_name="messages", verbose_name=_("Комната"))
    sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name=_("Отправитель"))
    message = models.TextField(blank=True, null=True, verbose_name=_("Сообщение"))
    file = models.FileField(upload_to="chat_files/", blank=True, null=True, verbose_name=_("Файл"))
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name=_("Время отправки"))

    class Meta:
        verbose_name = _("Сообщение")
        verbose_name_plural = _("Сообщения")

    def __str__(self):
        return f"[{self.timestamp}] {self.sender}: {self.message or '📎 File'}"

    @property
    def short_message(self):
        """Короткий текст сообщения для списка в админке"""
        if self.message:
            return self.message[:30] + ("..." if len(self.message) > 30 else "")
        return "📎 File"
