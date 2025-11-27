from django.utils.translation import gettext_lazy as _
# notifications/models.py
from django.db import models
from django.conf import settings
from wagtail.snippets.models import register_snippet

# УБРАЛ import send_push_notification отсюда


# ========================
# Подписки на товары
# ========================
class ProductSubscription(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="product_subscriptions"
    )
    product = models.ForeignKey(
        "shop.Product",
        on_delete=models.CASCADE,
        related_name="subscriptions"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "product")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.username} → {getattr(self.product, 'name', _('Без названия'))}"


# ========================
# Группы пользователей для уведомлений
# ========================
class NotificationGroup(models.Model):
    name = models.CharField(max_length=100)
    users = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="notification_groups"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


# ========================
# Шаблоны уведомлений
# ========================
@register_snippet
class NotificationTemplate(models.Model):
    TYPE_CHOICES = [
        ("promo", _('Акция')),
        ("order", _('Заказ')),
        ("system", _('Системное')),
    ]

    title = models.CharField(max_length=255)
    message = models.TextField()
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default="system")
    send_to_all = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"[{self.type}] {self.title}"

    # ====== Метод массовой отправки ======
    def send(self, users=None, group=None):
        """
        Отправка уведомления:
        - Если send_to_all=True → всем пользователям.
        - Если указан group → всем пользователям группы.
        - Если указан список users → только им.
        """
        from django.contrib.auth import get_user_model
        User = get_user_model()
        from .models import Notification
        from .utils import send_push_notification  # импорт внутри метода ⚡

        if self.send_to_all:
            users = User.objects.all()
        elif group:
            users = group.users.all()
        elif not users:
            return 0  # Некому отправлять

        count = 0
        for user in users:
            Notification.objects.create(
                user=user,
                title=self.title,
                message=self.message,
                type=self.type
            )
            send_push_notification(user, self.title, self.message)
            count += 1
        return count


# ========================
# Уведомления
# ========================
class Notification(models.Model):
    TYPE_CHOICES = [
        ("promo", _('Акция')),
        ("order", _('Заказ')),
        ("system", _('Системное')),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notifications",
        null=True,
        blank=True
    )
    title = models.CharField(max_length=255)
    message = models.TextField()
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default="system")
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"[{self.type}] {self.title} → {self.user.username if self.user else _('Все')}"