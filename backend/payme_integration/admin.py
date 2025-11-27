from django.contrib import admin
from .models import Transaction

from django.utils.translation import gettext_lazy as _
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['trans_id', 'order', 'order_user', 'amount', 'status', 'create_time', 'pay_time']
    search_fields = ['trans_id', 'order__id', 'order__user__username']

    def order_user(self, obj):
        return obj.order.user.username
    order_user.short_description = _('Клиент')

admin.site.register(Transaction, TransactionAdmin)