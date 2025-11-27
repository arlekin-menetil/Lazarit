from django.utils.translation import gettext_lazy as _
# shop/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, ProductViewSet, FavoriteViewSet, ShopCartItemViewSet
from .api_views import UploadProductsExcelAPIView
from . import admin_views  # для админского импорта

router = DefaultRouter()
router.register(r"categories", CategoryViewSet, basename="category")
router.register(r"products", ProductViewSet, basename="product")
router.register(r"favorites", FavoriteViewSet, basename="favorite")
router.register(r"cart", ShopCartItemViewSet, basename="cart")

# Дополнительные пути
extra_urls = [
    path(
        "favorites/clear/",
        FavoriteViewSet.as_view({"delete": "clear_favorites"}),
        name="favorites-clear",
    ),
    path(
        "cart/clear/",
        ShopCartItemViewSet.as_view({"delete": "clear_cart"}),
        name="cart-clear",
    ),
    path(
        "cart/<int:pk>/update-quantity/",
        ShopCartItemViewSet.as_view({"patch": "update_quantity"}),
        name="cart-update-quantity",
    ),

    # ✅ API импорт Excel
    path("upload-products/", UploadProductsExcelAPIView.as_view(), name="upload-products"),

    # ✅ Админский импорт Excel (через форму)
    path("import-products/", admin_views.import_products, name="import-products"),

    # ✅ Страница импорта товаров для Wagtail меню
    # используется в wagtail_hooks.py → reverse("shop_import_excel")
    path("import-excel/", admin_views.import_products, name="shop_import_excel"),
]

urlpatterns = [
    path("", include(router.urls)),
    path("", include(extra_urls)),
]
