from django.utils.translation import gettext_lazy as _
# orders/urls.py
from django.urls import path
from .views import (
    CartItemListCreateView,
    CartItemDetailView,
    OrderListCreateView,
    OrderDetailView,
    OrderUpdateStatusView,
    OrderStatusLogListView,
    OrderExportView,
    OrderDeleteView,
    AssignCourierView,  # добавлено
)

app_name = "orders"

urlpatterns = [
    # -------------------------
    #  КОРЗИНА
    # -------------------------
    path("cart/", CartItemListCreateView.as_view(), name="cart-list-create"),
    path("cart/<int:pk>/", CartItemDetailView.as_view(), name="cart-detail"),

    # -------------------------
    #  ЗАКАЗЫ
    # -------------------------
    path("orders/", OrderListCreateView.as_view(), name="order-list-create"),
    path("orders/<int:pk>/", OrderDetailView.as_view(), name="order-detail"),
    path("orders/<int:pk>/update-status/", OrderUpdateStatusView.as_view(), name="order-update-status"),
    path("orders/<int:pk>/status-log/", OrderStatusLogListView.as_view(), name="order-status-log"),
    path("orders/export/csv/", OrderExportView.as_view(), name="order-export-csv"),
    path("orders/<int:pk>/delete/", OrderDeleteView.as_view(), name="order-delete"),
    path("orders/<int:pk>/assign-courier/", AssignCourierView.as_view(), name="order-assign-courier"),  # новый маршрут
]
