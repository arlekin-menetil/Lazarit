from django.utils.translation import gettext_lazy as _
from import_export import resources
from .models import Product

class ProductResource(resources.ModelResource):
    class Meta:
        model = Product
        fields = ("id", "category", "name", "slug", "sku", "price", "discount_price", "stock", "is_active", "is_popular")
