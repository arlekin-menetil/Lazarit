from django.utils.translation import gettext_lazy as _
from django.db import models
from django.db.models import Count
from django.utils import timezone
from users.models import CustomUser


# ==========================================================
# 📌 Marketing Campaign
# ==========================================================
class Campaign(models.Model):
    """Маркетинговая кампания"""

    name = models.CharField(
        max_length=255,
        verbose_name=_("Название"),
    )
    description = models.TextField(
        blank=True,
        verbose_name=_("Описание"),
    )
    start_at = models.DateTimeField(
        default=timezone.now,
        verbose_name=_("Дата начала"),
    )
    end_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name=_("Дата окончания"),
    )
    active = models.BooleanField(
        default=True,
        verbose_name=_("Активна"),
    )

    segments = models.ManyToManyField(
        "Segment",
        related_name="campaigns",
        blank=True,
        verbose_name=_("Сегменты"),
    )

    class Meta:
        verbose_name = _("Кампания")
        verbose_name_plural = _("Кампании")

    def __str__(self):
        return self.name


# ==========================================================
# 📌 Segment
# ==========================================================
class Segment(models.Model):
    """Сегментация пользователей"""

    name = models.CharField(
        max_length=255,
        verbose_name=_("Название"),
    )
    users = models.ManyToManyField(
        CustomUser,
        blank=True,
        verbose_name=_("Пользователи"),
    )

    min_orders = models.PositiveIntegerField(
        default=0,
        verbose_name=_("Минимальное число заказов"),
        help_text=_("Минимальное число заказов"),
    )
    registered_after = models.DateField(
        null=True,
        blank=True,
        verbose_name=_("Дата регистрации после"),
        help_text=_("Дата регистрации после"),
    )
    last_active_days = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name=_("Активен последние X дней"),
        help_text=_("Активен последние X дней"),
    )

    class Meta:
        verbose_name = _("Сегмент")
        verbose_name_plural = _("Сегменты")

    def generate_users(self):
        """Формируем пользователей по правилам сегмента"""
        qs = CustomUser.objects.all()

        if self.min_orders > 0:
            qs = qs.annotate(order_count=Count("orders")).filter(order_count__gte=self.min_orders)

        if self.registered_after:
            qs = qs.filter(date_joined__date__gte=self.registered_after)

        if self.last_active_days:
            since = timezone.now() - timezone.timedelta(days=self.last_active_days)
            qs = qs.filter(last_login__gte=since)

        self.users.set(qs.distinct())
        return self.users.all()

    def __str__(self):
        return self.name


# ==========================================================
# 📌 Message Template
# ==========================================================
class MessageTemplate(models.Model):
    """Шаблон рассылки"""

    TYPE_CHOICES = (
        ('email', _('Email')),
        ('push', _('Push Notification')),
        ('sms', _('SMS')),
    )

    campaign = models.ForeignKey(
        Campaign,
        on_delete=models.CASCADE,
        related_name='messages',
        verbose_name=_("Кампания"),
    )
    title = models.CharField(
        max_length=255,
        verbose_name=_("Заголовок"),
    )
    body = models.TextField(
        verbose_name=_("Текст сообщения"),
    )
    message_type = models.CharField(
        max_length=10,
        choices=TYPE_CHOICES,
        default='email',
        verbose_name=_("Тип"),
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("Дата создания"),
    )

    class Meta:
        verbose_name = _("Шаблон сообщения")
        verbose_name_plural = _("Шаблоны сообщений")

    def __str__(self):
        return f"{self.campaign.name} - {self.message_type}"


# ==========================================================
# 📌 Campaign Logs
# ==========================================================
class CampaignLog(models.Model):
    """Логи отправленных сообщений"""

    TYPE_CHOICES = (
        ('email', _('Email')),
        ('push', _('Push Notification')),
        ('sms', _('SMS')),
    )

    campaign = models.ForeignKey(
        Campaign,
        on_delete=models.CASCADE,
        related_name="logs",
        verbose_name=_("Кампания"),
    )
    user = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="campaign_logs",
        verbose_name=_("Пользователь"),
    )
    message_type = models.CharField(
        max_length=10,
        choices=TYPE_CHOICES,
        verbose_name=_("Тип сообщения"),
    )
    status = models.CharField(
        max_length=20,
        default='pending',
        verbose_name=_("Статус"),
    )
    sent_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name=_("Дата отправки"),
    )
    error_message = models.TextField(
        blank=True,
        null=True,
        verbose_name=_("Сообщение об ошибке"),
    )

    class Meta:
        verbose_name = _("Лог кампании")
        verbose_name_plural = _("Логи кампаний")

    def __str__(self):
        return f"{self.campaign.name} → {self.user.username} ({self.status})"


# ==========================================================
# 📌 Promo codes
# ==========================================================
class PromoCode(models.Model):
    """Промокоды"""

    code = models.CharField(
        max_length=50,
        unique=True,
        verbose_name=_("Код"),
    )
    discount_percent = models.PositiveIntegerField(
        default=0,
        verbose_name=_("Скидка (%)"),
        help_text=_("Скидка в процентах"),
    )
    discount_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name=_("Фиксированная скидка"),
        help_text=_("Фиксированная скидка в валюте"),
    )
    valid_from = models.DateTimeField(
        default=timezone.now,
        verbose_name=_("Действует с"),
    )
    valid_until = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name=_("Действует до"),
    )
    usage_limit = models.PositiveIntegerField(
        default=1,
        verbose_name=_("Лимит использований"),
        help_text=_("Сколько раз можно использовать"),
    )
    used_count = models.PositiveIntegerField(
        default=0,
        verbose_name=_("Использовано"),
    )
    campaign = models.ForeignKey(
        Campaign,
        on_delete=models.CASCADE,
        related_name="promo_codes",
        null=True,
        blank=True,
        verbose_name=_("Кампания"),
    )

    class Meta:
        verbose_name = _("Промокод")
        verbose_name_plural = _("Промокоды")

    def is_valid(self):
        """Проверка валидности промокода"""
        now = timezone.now()
        if self.valid_until and now > self.valid_until:
            return False
        if self.used_count >= self.usage_limit:
            return False
        return True

    def use(self):
        """Использование промокода"""
        if self.is_valid():
            self.used_count += 1
            self.save()
            return True
        return False

    def __str__(self):
        return f"{self.code} ({self.discount_percent}% / {self.discount_amount})"
