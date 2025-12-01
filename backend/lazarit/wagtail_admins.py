# lazarit/wagtail_admins.py
from django.urls import path
from django.http import HttpResponse
from django.utils.html import format_html
from wagtail_modeladmin.options import ModelAdmin, ModelAdminGroup, modeladmin_register
from wagtail.admin.modal_workflow import render_modal_workflow
from import_export import resources
from django.utils.translation import gettext_lazy as _
import tablib

# ===== Импорты моделей =====
from users.models import CustomUser
from shop.models import (
    Product,
    Category,
    ShopCartItem,
    Review,  # <-- корректная модель отзывов (замена ProductReview)
)
from orders.models import Order, OrderItem, Cart, CartItem, OrderStatusLog
from chat.models import ChatRoom, ChatMessage, ChatParticipant
from marketing.models import Campaign, Segment, MessageTemplate, CampaignLog, PromoCode
from notifications.models import Notification, ProductSubscription, NotificationTemplate, NotificationGroup


# ======================
# Ресурсы для импорта/экспорта
# ======================
class ProductResource(resources.ModelResource):
    class Meta:
        model = Product
        fields = (
            "id", "category", "name", "slug", "sku", "price",
            "discount_price", "stock", "is_active", "is_popular", "created_at"
        )
        export_order = fields


# ======================
# Admin для товаров
# ======================
class ProductAdmin(ModelAdmin):
    model = Product
    menu_label = _("Товары")
    menu_icon = "tag"
    menu_order = 210

    list_display = (
        "image_preview",
        "name",
        "price",
        "discount_price",
        "stock",
        "average_rating_display",
        "is_active",
        "is_popular",
        "created_at",
    )
    list_filter = ("is_active", "is_popular", "category",)
    search_fields = ("name", "description", "sku")
    resource_class = ProductResource

    # картинка-превью (маленькая) в списке
    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:64px;height:64px;object-fit:cover;border-radius:6px;" />',
                obj.image.url
            )
        return "—"
    image_preview.short_description = _("Изображение")
    image_preview.allow_tags = True

    # средний рейтинг (почему бы и нет)
    def average_rating_display(self, obj):
        try:
            avg = getattr(obj, "average_rating", None)
            if avg is None:
                # fallback: compute if property not present
                reviews = getattr(obj, "reviews", None)
                if reviews is not None and reviews.exists():
                    avg = round(sum(r.rating for r in reviews.all()) / reviews.count(), 1)
                else:
                    avg = 0
            if avg == 0:
                return "—"
            # отображаем с звёздочкой
            return f"{avg} ⭐"
        except Exception:
            return "—"
    average_rating_display.short_description = _("Рейтинг")

    # дополнительные кастомные URL'ы для экспорта/импорта
    def get_admin_urls(self):
        urls = super().get_admin_urls()
        custom_urls = [
            path("export-excel/", self.export_excel_view, name="product_export_excel"),
            path("import-excel/", self.import_excel_modal, name="product_import_excel_modal"),
        ]
        return custom_urls + urls

    def export_excel_view(self, request):
        dataset = self.resource_class().export()
        response = HttpResponse(
            dataset.xlsx,
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        response["Content-Disposition"] = 'attachment; filename="products.xlsx"'
        return response

    def import_excel_modal(self, request):
        if request.method == "POST" and request.FILES.get("file"):
            file = request.FILES["file"]
            data = tablib.Dataset().load(file.read(), format='xlsx')
            created = 0
            updated = 0
            for row in data.dict:
                obj, created_flag = Product.objects.update_or_create(
                    slug=row.get("slug") or None,
                    defaults={
                        "name": row.get("name") or "",
                        "category_id": row.get("category_id") or None,
                        "sku": row.get("sku") or "",
                        "price": row.get("price") or 0,
                        "discount_price": row.get("discount_price") or None,
                        "stock": row.get("stock") or 0,
                        "is_active": row.get("is_active", True),
                        "is_popular": row.get("is_popular", False),
                    }
                )
                if created_flag:
                    created += 1
                else:
                    updated += 1

            return render_modal_workflow(
                request,
                None,
                None,
                json_data={
                    "step": "success",
                    "message": _("Импорт завершён: %(created)s создано, %(updated)s обновлено.") % {
                        "created": created, "updated": updated
                    }
                }
            )

        return render_modal_workflow(
            request,
            'shop/import_excel_modal.html',
            None,
            json_data={"step": "form"}
        )


# ======================
# Категории
# ======================
class CategoryAdmin(ModelAdmin):
    model = Category
    menu_label = _("Категории")
    menu_icon = "folder-open-inverse"
    menu_order = 205
    list_display = ("name", "created_at")
    search_fields = ("name",)


# ======================
# Отзывы (Review)
# ======================
class ReviewAdmin(ModelAdmin):
    model = Review
    menu_label = _("Отзывы")
    menu_icon = "star"
    menu_order = 215

    list_display = ("product", "user", "rating", "short_text", "created_at")
    list_filter = ("rating", "created_at")
    search_fields = ("product__name", "user__username", "text")

    def short_text(self, obj):
        if not obj.text:
            return "—"
        return (obj.text[:80] + "...") if len(obj.text) > 80 else obj.text
    short_text.short_description = _("Отзыв (фрагмент)")


# ======================
# Корзина / shop cart items
# ======================
class ShopCartItemAdmin(ModelAdmin):
    model = ShopCartItem
    menu_label = _("Корзина")
    menu_icon = "form"
    menu_order = 220
    list_display = ("user", "product", "quantity", "created_at")
    search_fields = ("user__username", "product__name")


# ======================
# Заказы
# ======================
class OrderAdmin(ModelAdmin):
    model = Order
    menu_label = _("Заказы")
    menu_icon = "list-ul"
    menu_order = 230
    list_display = ("id", "user", "status", "created_at", "updated_at")
    list_filter = ("status", "created_at")
    search_fields = ("id", "user__username")


class OrderItemAdmin(ModelAdmin):
    model = OrderItem
    menu_label = _("Элементы заказов")
    menu_icon = "list-ul"
    menu_order = 235
    list_display = ("order", "product", "quantity", "price", "total_price")
    search_fields = ("order__id", "product__name")


class CartAdmin(ModelAdmin):
    model = Cart
    menu_label = _("Корзины (сессии)")
    menu_icon = "form"
    menu_order = 240


class CartItemAdmin(ModelAdmin):
    model = CartItem
    menu_label = _("Товары в корзинах")
    menu_icon = "plus-inverse"
    menu_order = 245


class OrderStatusLogAdmin(ModelAdmin):
    model = OrderStatusLog
    menu_label = _("Логи статусов заказов")
    menu_icon = "history"
    menu_order = 250
    list_display = ("order", "old_status", "new_status", "changed_by", "created_at")
    list_filter = ("old_status", "new_status", "created_at")
    search_fields = ("order__id", "changed_by__username")


# ======================
# Чат (если нужно)
# ======================
class ChatRoomAdmin(ModelAdmin):
    model = ChatRoom
    menu_label = _("Чаты")
    menu_icon = "site"
    menu_order = 300
    list_display = ("name", "created_at")
    search_fields = ("name",)


class ChatParticipantAdmin(ModelAdmin):
    model = ChatParticipant
    menu_label = _("Участники чата")
    menu_icon = "user"
    menu_order = 305
    list_display = ("user", "role", "room")
    search_fields = ("user__username", "room__name")


class ChatMessageAdmin(ModelAdmin):
    model = ChatMessage
    menu_label = _("Сообщения")
    menu_icon = "mail"
    menu_order = 310
    list_display = ("room", "sender", "short_message", "timestamp")
    search_fields = ("message", "sender__username", "room__name")


# ======================
# Маркетинг
# ======================
class CampaignAdmin(ModelAdmin):
    model = Campaign
    menu_label = _("Кампании")
    menu_icon = "mail"
    menu_order = 400
    list_display = ("name", "active", "start_at", "end_at")
    list_filter = ("active",)
    search_fields = ("name",)


class SegmentAdmin(ModelAdmin):
    model = Segment
    menu_label = _("Сегменты")
    menu_icon = "group"
    menu_order = 410
    list_display = ("name", "min_orders", "registered_after", "last_active_days")
    search_fields = ("name",)


class MessageTemplateAdmin(ModelAdmin):
    model = MessageTemplate
    menu_label = _("Шаблоны сообщений")
    menu_icon = "doc-full"
    menu_order = 420
    list_display = ("title", "message_type", "campaign")
    list_filter = ("message_type",)
    search_fields = ("title", "body")


class CampaignLogAdmin(ModelAdmin):
    model = CampaignLog
    menu_label = _("Логи кампаний")
    menu_icon = "list-ul"
    menu_order = 430
    list_display = ("campaign", "user", "message_type", "status", "sent_at")
    list_filter = ("message_type", "status")
    search_fields = ("user__username", "campaign__name")


class PromoCodeAdmin(ModelAdmin):
    model = PromoCode
    menu_label = _("Промокоды")
    menu_icon = "gift"
    menu_order = 435
    search_fields = ("code",)


# ======================
# Уведомления
# ======================
class NotificationGroupAdmin(ModelAdmin):
    model = NotificationGroup
    menu_label = _("Группы пользователей")
    menu_icon = "group"
    menu_order = 500


class NotificationAdmin(ModelAdmin):
    model = Notification
    menu_label = _("Уведомления")
    menu_icon = "bell"
    menu_order = 505
    list_display = ("title", "type", "user", "is_read", "created_at")
    search_fields = ("title", "message", "user__username")


class ProductSubscriptionAdmin(ModelAdmin):
    model = ProductSubscription
    menu_label = _("Подписки")
    menu_icon = "mail"
    menu_order = 510
    list_display = ("user", "product", "created_at")
    search_fields = ("user__username", "product__name")


class NotificationTemplateAdmin(ModelAdmin):
    model = NotificationTemplate
    menu_label = _("Шаблоны уведомлений")
    menu_icon = "doc-full"
    menu_order = 515
    list_display = ("title", "type", "send_to_all", "created_at")
    search_fields = ("title", "message")


# ======================
# Группы меню — собираем всё вместе
# ======================
class ShopGroup(ModelAdminGroup):
    menu_label = _("Магазин и заказы")
    menu_icon = "shopping-cart"
    menu_order = 200
    items = (
        ProductAdmin,
        CategoryAdmin,
        ReviewAdmin,          # отзывы
        OrderAdmin,
        OrderItemAdmin,
        CartAdmin,
        CartItemAdmin,
        ShopCartItemAdmin,
        OrderStatusLogAdmin,
    )


class ChatGroup(ModelAdminGroup):
    menu_label = _("Чаты")
    menu_icon = "site"
    menu_order = 300
    items = (ChatRoomAdmin, ChatParticipantAdmin, ChatMessageAdmin)


class MarketingGroup(ModelAdminGroup):
    menu_label = _("Маркетинг")
    menu_icon = "cogs"
    menu_order = 400
    items = (
        CampaignAdmin,
        SegmentAdmin,
        MessageTemplateAdmin,
        CampaignLogAdmin,
        PromoCodeAdmin,
    )


class NotificationsGroup(ModelAdminGroup):
    menu_label = _("Уведомления")
    menu_icon = "bell"
    menu_order = 500
    items = (
        NotificationGroupAdmin,
        NotificationAdmin,
        ProductSubscriptionAdmin,
        NotificationTemplateAdmin,
    )


# ======================
# Регистрация всех групп
# ======================
modeladmin_register(ShopGroup)
modeladmin_register(ChatGroup)
modeladmin_register(MarketingGroup)
modeladmin_register(NotificationsGroup)
