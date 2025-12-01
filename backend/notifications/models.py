from django.utils.translation import gettext_lazy as _
from django.db import models
from django.conf import settings
from wagtail.snippets.models import register_snippet


# ========================
# Подписки на товары
# ========================
class ProductSubscription(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="product_subscriptions",
        verbose_name=_("Пользователь"),
    )
    product = models.ForeignKey(
        "shop.Product",
        on_delete=models.CASCADE,
        related_name="subscriptions",
        verbose_name=_("Товар"),
    )
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name=_("Дата подписки")
    )

    class Meta:
        verbose_name = _("Подписка на товар")
        verbose_name_plural = _("Подписки на товары")
        unique_together = ("user", "product")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.username} → {getattr(self.product, 'name', _('Без названия'))}"


# ========================
# Группы уведомлений
# ========================
class NotificationGroup(models.Model):
    name = models.CharField(max_length=100, verbose_name=_("Название группы"))
    users = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="notification_groups",
        verbose_name=_("Пользователи"),
    )
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name=_("Дата создания")
    )

    class Meta:
        verbose_name = _("Группа уведомлений")
        verbose_name_plural = _("Группы уведомлений")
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

    title = models.CharField(
        max_length=255,
        verbose_name=_("Заголовок"),
    )
    message = models.TextField(
        verbose_name=_("Сообщение"),
    )
    type = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES,
        default="system",
        verbose_name=_("Тип уведомления"),
    )
    send_to_all = models.BooleanField(
        default=True,
        verbose_name=_("Отправить всем"),
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("Дата создания"),
    )

    class Meta:
        verbose_name = _("Шаблон уведомления")
        verbose_name_plural = _("Шаблоны уведомлений")
        ordering = ["-created_at"]

    def __str__(self):
        return f"[{dict(self.TYPE_CHOICES).get(self.type)}] {self.title}"

    # ====== Метод массовой отправки ======
    def send(self, users=None, group=None):
        """
        Отправка уведомлений:
        - send_to_all=True → всем
        - group → всем в группе
        - users → списку
        """
        from django.contrib.auth import get_user_model
        User = get_user_model()
        from .models import Notification
        from .utils import send_push_notification

        if self.send_to_all:
            users = User.objects.all()
        elif group:
            users = group.users.all()
        elif not users:
            return 0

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
        blank=True,
        verbose_name=_("Пользователь"),
    )
    title = models.CharField(
        max_length=255,
        verbose_name=_("Заголовок"),
    )
    message = models.TextField(
        verbose_name=_("Сообщение"),
    )
    type = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES,
        default="system",
        verbose_name=_("Тип"),
    )
    is_read = models.BooleanField(
        default=False,
        verbose_name=_("Прочитано"),
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("Дата создания"),
    )

    class Meta:
        verbose_name = _("Уведомление")
        verbose_name_plural = _("Уведомления")
        ordering = ["-created_at"]

    def __str__(self):
        user = self.user.username if self.user else _("Все")
        return f"[{dict(self.TYPE_CHOICES).get(self.type)}] {self.title} → {user}"
