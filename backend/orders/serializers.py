from django.utils.translation import gettext_lazy as _
# orders/serializers.py
from rest_framework import serializers
from .models import Order, OrderItem, CartItem, Cart, OrderStatusLog
from shop.models import Product

# =========================
#  СЕРИАЛИЗАТОРЫ КОРЗИНЫ
# =========================
class CartItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)
    total_price = serializers.SerializerMethodField()

    class Meta:
        model = CartItem
        fields = ["id", "product", "product_name", "quantity", "total_price"]

    def get_total_price(self, obj):
        return obj.total_price

    def create(self, validated_data):
        validated_data["cart"] = self.context.get("cart")
        return super().create(validated_data)


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)
    total_price = serializers.SerializerMethodField()

    class Meta:
        model = Cart
        fields = ["id", "user", "items", "total_price"]
        read_only_fields = ["user", "total_price"]

    def get_total_price(self, obj):
        return obj.total_price


# =========================
#  СЕРИАЛИЗАТОРЫ ЗАКАЗОВ
# =========================
class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)
    total_price = serializers.SerializerMethodField()

    class Meta:
        model = OrderItem
        fields = ["id", "product", "product_name", "quantity", "price", "total_price"]

    def get_total_price(self, obj):
        return obj.total_price


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    customer_name = serializers.CharField(source="customer.username", read_only=True)
    total_price = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = [
            "id",
            "customer",
            "customer_name",
            "created_at",
            "updated_at",
            "status",
            "total_price",
            "items",
        ]
        read_only_fields = ["customer", "total_price"]

    def get_total_price(self, obj):
        return obj.total_price

    def create(self, validated_data):
        user = self.context["request"].user
        validated_data["customer"] = user
        return super().create(validated_data)


# =========================
#  СЕРИАЛИЗАТОР ЛОГОВ СТАТУСОВ ЗАКАЗОВ
# =========================
class OrderStatusLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderStatusLog
        fields = "__all__"
