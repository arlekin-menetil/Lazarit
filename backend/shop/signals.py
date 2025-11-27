from django.utils.translation import gettext_lazy as _
# shop/signals.py
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from shop.models import Product, Category


@receiver(post_save, sender=Product)
def product_saved(sender, instance, created, **kwargs):
    if created:
        print(f"🟢 Новый продукт добавлен: {instance.name}")
    else:
        print(f"🟡 Продукт обновлен: {instance.name}")


@receiver(post_delete, sender=Product)
def product_deleted(sender, instance, **kwargs):
    print(f"🔴 Продукт удалён: {instance.name}")


@receiver(post_save, sender=Category)
def category_saved(sender, instance, created, **kwargs):
    if created:
        print(f"🟢 Новая категория создана: {instance.name}")
    else:
        print(f"🟡 Категория обновлена: {instance.name}")


@receiver(post_delete, sender=Category)
def category_deleted(sender, instance, **kwargs):
    print(f"🔴 Категория удалена: {instance.name}")
