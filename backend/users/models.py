from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _  # ✅ обязательно для переводов


class CustomUser(AbstractUser):
    is_courier = models.BooleanField(default=False, verbose_name=_('Курьер'))
    phone_number = models.CharField(max_length=20, blank=True, null=True, verbose_name=_('Телефон'))
    profile_image = models.ImageField(upload_to="user_profiles/", blank=True, null=True, verbose_name=_('Фото профиля'))
    address = models.CharField(max_length=255, blank=True, null=True, verbose_name=_('Адрес'))

    class Meta:
        verbose_name = _('Пользователь')
        verbose_name_plural = _('Пользователи')

    def __str__(self):
        role = " (курьер)" if self.is_courier else ""
        return f"{self.username}{role}"

    def get_full_info(self):
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "phone_number": self.phone_number,
            "is_courier": self.is_courier,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "profile_image": self.profile_image.url if self.profile_image else None,
            "address": self.address,
            "last_login": self.last_login,
            "date_joined": self.date_joined,
        }


class UserDevice(models.Model):
    user = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="devices",
        verbose_name=_('Пользователь')
    )
    fcm_token = models.CharField(_("FCM токен"), max_length=255, unique=True)
    device_type = models.CharField(_('Тип устройства'), max_length=50, blank=True, null=True)
    created_at = models.DateTimeField(_('Дата добавления'), auto_now_add=True)

    class Meta:
        verbose_name = _('Устройство пользователя')
        verbose_name_plural = _('Устройства пользователей')

    def __str__(self):
        return f"{self.user.username} - {self.device_type or 'device'}"
