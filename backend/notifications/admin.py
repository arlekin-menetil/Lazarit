from django.utils.translation import gettext_lazy as _
# notifications/admin.py
from django.contrib import admin
from .models import Notification, NotificationGroup, NotificationTemplate, ProductSubscription

@admin.register(NotificationTemplate)
class NotificationTemplateAdmin(admin.ModelAdmin):
    list_display = ("title", "type", "send_to_all", "created_at")
    actions = ["send_notifications"]

    def send_notifications(self, request, queryset):
        total = 0
        for template in queryset:
            total += template.send()
        self.message_user(request, f_('Уведомления отправлены ({total} шт.)'))
    send_notifications.short_description = "📩 Отправить выбранные уведомления"