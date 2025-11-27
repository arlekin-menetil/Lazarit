from django.utils.translation import gettext_lazy as _
# orders/models.py
from django.db import models
from django.conf import settings
from shop.models import Product
from decimal import Decimal, ROUND_HALF_UP
from notifications.utils import send_push_notification

# ==================== Cart ====================
class Cart(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="carts",
        verbose_name=_('Пользователь')
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('Дата создания'))

    class Meta:
        verbose_name = _('Корзина')
        verbose_name_plural = _('Корзины')

    def __str__(self):
        return f_('Корзина пользователя {self.user.username}')

    @property
    def total_price(self):
        total = sum(item.total_price for item in self.items.all())
        return Decimal(total).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


class CartItem(models.Model):
    cart = models.ForeignKey(
        Cart,
        on_delete=models.CASCADE,
        related_name="items",
        verbose_name=_('Корзина')
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="cart_items_orders",
        verbose_name=_('Товар')
    )
    quantity = models.PositiveIntegerField(default=1, verbose_name=_('Количество'))

    class Meta:
        verbose_name = _('Элемент корзины')
        verbose_name_plural = _('Элементы корзины')
        constraints = [
            models.UniqueConstraint(fields=['cart', 'product'], name='unique_cart_product')
        ]

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

    @property
    def total_price(self):
        price = self.product.discount_price or self.product.price
        return (price * self.quantity).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


# ==================== Order ====================
class Order(models.Model):
    STATUS_PENDING = "pending"        # В обработке
    STATUS_PAID = "paid"              # Оплачен
    STATUS_ASSIGNED = "assigned"      # Назначен курьер
    STATUS_SHIPPED = "shipped"        # Доставляется
    STATUS_DELIVERED = "delivered"    # Доставлен
    STATUS_CANCELED = "canceled"      # Отменён

    STATUS_CHOICES = [
        (STATUS_PENDING, _('В обработке')),
        (STATUS_PAID, _('Оплачен')),
        (STATUS_ASSIGNED, _('Назначен курьер')),
        (STATUS_SHIPPED, _('Доставляется')),
        (STATUS_DELIVERED, _('Доставлен')),
        (STATUS_CANCELED, _('Отменён')),
    ]

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="orders",
        verbose_name=_('Клиент')
    )
    courier = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="courier_orders",
        verbose_name=_('Курьер')
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('Дата создания'))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_('Дата обновления'))
    total_price = models.DecimalField(
        max_digits=10, decimal_places=2, default=Decimal("0.00"), verbose_name=_('Общая сумма')
    )
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING, verbose_name=_('Статус')
    )

    class Meta:
        verbose_name = _('Заказ')
        verbose_name_plural = _('Заказы')
        ordering = ["-created_at"]

    def __str__(self):
        return f_('Заказ #{self.id} от {self.customer.username}')

    def update_total_price(self):
        total = sum(item.total_price for item in self.items.all())
        self.total_price = Decimal(total).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        self.save()

    def assign_courier(self, courier, assigned_by):
        """
        Назначение курьера на заказ.
        Автоматически логирует изменение статуса и отправляет push-уведомление.
        """
        old_status = self.status
        self.courier = courier
        self.status = self.STATUS_ASSIGNED
        self.save()

        # Логирование
        OrderStatusLog.objects.create(
            order=self,
            old_status=old_status,
            new_status=self.status,
            changed_by=assigned_by
        )

        # Push уведомление курьеру
        send_push_notification(
            courier,
            title=f_('Новый заказ #{self.id}'),
            message=f_('Вам назначен заказ от {self.customer.username}')
        )


# ==================== OrderItem ====================
class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items",
        verbose_name=_('Заказ')
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="order_items_orders",
        verbose_name=_('Товар')
    )
    quantity = models.PositiveIntegerField(default=1, verbose_name=_('Количество'))
    price = models.DecimalField(
        max_digits=10, decimal_places=2, verbose_name=_('Цена за единицу')
    )

    class Meta:
        verbose_name = _('Элемент заказа')
        verbose_name_plural = _('Элементы заказа')
        constraints = [
            models.UniqueConstraint(fields=['order', 'product'], name='unique_order_product')
        ]

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

    @property
    def total_price(self):
        return (self.price * self.quantity).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


# ==================== OrderStatusLog ====================
class OrderStatusLog(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="status_logs",
        verbose_name=_('Заказ')
    )
    old_status = models.CharField(max_length=20, verbose_name=_('Старый статус'))
    new_status = models.CharField(max_length=20, verbose_name=_('Новый статус'))
    changed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name=_('Изменил')
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('Дата изменения'))

    class Meta:
        verbose_name = _('Лог изменения статуса заказа')
        verbose_name_plural = _('Логи изменения статусов')
        ordering = ["-created_at"]

    def __str__(self):
        return f_('Заказ #{self.order.id}: {self.old_status} → {self.new_status}')