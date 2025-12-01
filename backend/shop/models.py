#shop/models.py
from django.db import models
from django.contrib.auth import get_user_model
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _

User = get_user_model()


# -------------------
# Категории
# -------------------
class Category(models.Model):
    name = models.CharField(
        max_length=255,
        unique=True,
        verbose_name=_("Название категории")
    )
    slug = models.SlugField(
        max_length=255,
        unique=True,
        blank=True,
        verbose_name=_("Слаг (URL)")
    )
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name=_("Описание категории")
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("Дата создания")
    )

    class Meta:
        verbose_name = _("Категория")
        verbose_name_plural = _("Категории")
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


# -------------------
# Товары
# -------------------
class Product(models.Model):
    category = models.ForeignKey(
        Category,
        related_name="products",
        on_delete=models.CASCADE,
        verbose_name=_("Категория")
    )
    name = models.CharField(
        max_length=255,
        verbose_name=_("Название товара")
    )
    slug = models.SlugField(
        max_length=255,
        unique=True,
        blank=True,
        verbose_name=_("Слаг (URL)")
    )
    sku = models.CharField(
        max_length=255,
        blank=True,
        verbose_name=_("Артикул")
    )
    description = models.TextField(
        blank=True,
        verbose_name=_("Описание")
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name=_("Цена")
    )
    discount_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name=_("Цена со скидкой")
    )
    stock = models.PositiveIntegerField(
        default=0,
        verbose_name=_("Количество на складе")
    )
    image = models.ImageField(
        upload_to="products/",
        blank=True,
        null=True,
        verbose_name=_("Изображение")
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name=_("Активен")
    )
    is_popular = models.BooleanField(
        default=False,
        verbose_name=_("Популярный продукт")
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("Дата создания")
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name=_("Дата обновления")
    )

    class Meta:
        verbose_name = _("Товар")
        verbose_name_plural = _("Товары")
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    # Средний рейтинг (dynamic property)
    @property
    def average_rating(self):
        reviews = self.reviews.all()
        if not reviews.exists():
            return 0
        return round(sum(r.rating for r in reviews) / reviews.count(), 1)


# -------------------
# Избранное
# -------------------
class Favorite(models.Model):
    user = models.ForeignKey(
        User,
        related_name="favorites",
        on_delete=models.CASCADE,
        verbose_name=_("Пользователь")
    )
    product = models.ForeignKey(
        Product,
        related_name="favorites",
        on_delete=models.CASCADE,
        verbose_name=_("Товар")
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("Дата добавления")
    )

    class Meta:
        verbose_name = _("Избранное")
        verbose_name_plural = _("Избранное")
        unique_together = ("user", "product")

    def __str__(self):
        return f"{self.user.username} → {self.product.name}"


# -------------------
# Корзина
# -------------------
class ShopCartItem(models.Model):
    user = models.ForeignKey(
        User,
        related_name="cart_items_shop",
        on_delete=models.CASCADE,
        verbose_name=_("Пользователь")
    )
    product = models.ForeignKey(
        Product,
        related_name="cart_items_shop",
        on_delete=models.CASCADE,
        verbose_name=_("Товар")
    )
    quantity = models.PositiveIntegerField(
        default=1,
        verbose_name=_("Количество")
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("Дата добавления")
    )

    class Meta:
        verbose_name = _("Корзина")
        verbose_name_plural = _("Корзина")
        unique_together = ("user", "product")

    def __str__(self):
        return f"{self.product.name} × {self.quantity}"

    @property
    def total_price(self):
        return (self.product.discount_price or self.product.price) * self.quantity


# -------------------
# Заказы
# -------------------
class Order(models.Model):
    STATUS_CHOICES = [
        ("new", _("Новый")),
        ("processing", _("В обработке")),
        ("shipped", _("Отправлен")),
        ("completed", _("Выполнен")),
        ("cancelled", _("Отменён")),
    ]

    user = models.ForeignKey(
        User,
        related_name="shop_orders",
        on_delete=models.CASCADE,
        verbose_name=_("Пользователь")
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="new",
        verbose_name=_("Статус")
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("Дата создания")
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name=_("Дата обновления")
    )

    class Meta:
        verbose_name = _("Заказ")
        verbose_name_plural = _("Заказы")
        ordering = ["-created_at"]

    def __str__(self):
        return f"Заказ №{self.id} ({self.user.username})"


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        related_name="items",
        on_delete=models.CASCADE,
        verbose_name=_("Заказ")
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        verbose_name=_("Товар")
    )
    quantity = models.PositiveIntegerField(
        default=1,
        verbose_name=_("Количество")
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name=_("Цена за единицу")
    )

    class Meta:
        verbose_name = _("Элемент заказа")
        verbose_name_plural = _("Элементы заказов")

    def __str__(self):
        return f"{self.product.name} × {self.quantity}"

    @property
    def total_price(self):
        return self.price * self.quantity


# -------------------
# ОТЗЫВЫ
# -------------------
class Review(models.Model):
    product = models.ForeignKey(
        Product,
        related_name="reviews",
        on_delete=models.CASCADE,
        verbose_name=_("Товар")
    )
    user = models.ForeignKey(
        User,
        related_name="reviews",
        on_delete=models.CASCADE,
        verbose_name=_("Пользователь")
    )
    rating = models.PositiveSmallIntegerField(
        choices=[(i, f"{i} ⭐") for i in range(1, 6)],
        verbose_name=_("Оценка")
    )
    text = models.TextField(
        blank=True,
        verbose_name=_("Отзыв")
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("Дата создания")
    )

    class Meta:
        verbose_name = _("Отзыв")
        verbose_name_plural = _("Отзывы")
        unique_together = ("user", "product")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.product.name}: {self.rating} ⭐"
