from django.utils.translation import gettext_lazy as _
#shop/serializers.py
from rest_framework import serializers
from .models import Category, Product, Favorite, ShopCartItem

# ------------------- Category -------------------
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"

# ------------------- Product -------------------
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"

# ------------------- Favorite -------------------
class FavoriteSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(),
        source="product",
        write_only=True
    )

    class Meta:
        model = Favorite
        fields = ["id", "user", "product", "product_id", "created_at"]
        read_only_fields = ["user"]

    def create(self, validated_data):
        validated_data["user"] = self.context["request"].user
        return super().create(validated_data)

# ------------------- ShopCartItem -------------------
class CartItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(),
        source="product",
        write_only=True
    )
    total_price = serializers.SerializerMethodField()

    class Meta:
        model = ShopCartItem
        fields = ["id", "user", "product", "product_id", "quantity", "total_price", "created_at"]
        read_only_fields = ["user", "total_price"]

    def create(self, validated_data):
        validated_data["user"] = self.context["request"].user
        return super().create(validated_data)

    def get_total_price(self, obj):
        if obj.product.discount_price:
            return obj.product.discount_price * obj.quantity
        return obj.product.price * obj.quantity
