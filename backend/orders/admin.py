from django.utils.translation import gettext_lazy as _
# orders/admin.py
from django.contrib import admin
from .models import Cart, CartItem, Order, OrderItem, OrderStatusLog
import csv
from django.http import HttpResponse


# ========================
# Фильтр для статуса оплаты
# ========================
class PaymentStatusFilter(admin.SimpleListFilter):
    title = _('Статус оплаты')
    parameter_name = "is_paid"

    def lookups(self, request, model_admin):
        return [
            ("paid", "✅ Оплачен"),
            ("unpaid", "❌ Не оплачен"),
        ]

    def queryset(self, request, queryset):
        if self.value() == "paid":
            return queryset.filter(is_paid=True)
        if self.value() == "unpaid":
            return queryset.filter(is_paid=False)
        return queryset


# ========================
# Корзина
# ========================
@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ("user", "created_at")


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ("cart", "product", "quantity")


# ========================
# Заказы
# ========================
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "customer_name",
        "customer_email",
        "total_price_display",
        "status",
        "payment_status_display",
        "created_at",
        "updated_at",
    )
    list_filter = ("status", PaymentStatusFilter)  # <-- исправлено
    search_fields = ("customer__username", "customer__email", "id")
    actions = ["export_as_csv"]

    # ====== Методы для отображения полей клиента ======
    def customer_name(self, obj):
        return obj.customer.get_full_name() or obj.customer.username
    customer_name.short_description = _('Клиент')

    def customer_email(self, obj):
        return obj.customer.email
    customer_email.short_description = "Email клиента"

    # ====== Метод для отображения суммы заказа ======
    def total_price_display(self, obj):
        return obj.get_total_price()
    total_price_display.short_description = _('Сумма заказа')

    # ====== Метод для отображения статуса оплаты ======
    def payment_status_display(self, obj):
        return "✅ Оплачен" if getattr(obj, "is_paid", False) else "❌ Не оплачен"
    payment_status_display.short_description = _('Оплата')

    # ====== Экспорт в CSV ======
    def export_as_csv(self, request, queryset):
        meta = self.model._meta
        field_names = [field.name for field in meta.fields]

        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = "attachment; filename=orders.csv"
        writer = csv.writer(response)

        writer.writerow(field_names)
        for obj in queryset:
            writer.writerow([getattr(obj, field) for field in field_names])

        return response

    export_as_csv.short_description = _('Экспортировать в CSV')


# ========================
# Элементы заказа
# ========================
@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ("order", "product", "quantity", "price")


# ========================
# Лог изменения статусов
# ========================
@admin.register(OrderStatusLog)
class OrderStatusLogAdmin(admin.ModelAdmin):
    list_display = ("order", "old_status", "new_status", "changed_by", "created_at")
    list_filter = ("old_status", "new_status", "changed_by")
    search_fields = ("order__id", "changed_by__username")