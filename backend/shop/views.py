from django.utils.translation import gettext_lazy as _
#shop/views.py
from rest_framework import viewsets, status, serializers
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Category, Product, Favorite, ShopCartItem
from .serializers import CategorySerializer, ProductSerializer, FavoriteSerializer, CartItemSerializer

# ------------------- Category -------------------
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

# ------------------- Product -------------------
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

# ------------------- Favorite -------------------
class FavoriteViewSet(viewsets.ModelViewSet):
    serializer_class = FavoriteSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Favorite.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        product = serializer.validated_data['product']
        if Favorite.objects.filter(user=self.request.user, product=product).exists():
            raise serializers.ValidationError(_('Этот товар уже в избранном'))
        serializer.save(user=self.request.user)

    @action(detail=False, methods=["delete"], url_path="clear")
    def clear_favorites(self, request):
        deleted_count, _ = Favorite.objects.filter(user=request.user).delete()
        return Response({"deleted": deleted_count}, status=status.HTTP_204_NO_CONTENT)

# ------------------- ShopCartItem -------------------
class ShopCartItemViewSet(viewsets.ModelViewSet):
    serializer_class = CartItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ShopCartItem.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        product = serializer.validated_data['product']
        existing_item = ShopCartItem.objects.filter(user=self.request.user, product=product).first()
        if existing_item:
            existing_item.quantity += serializer.validated_data.get("quantity", 1)
            existing_item.save()
            raise serializers.ValidationError(_('Количество товара обновлено в корзине'))
        serializer.save(user=self.request.user)

    @action(detail=True, methods=["patch"], url_path="update-quantity")
    def update_quantity(self, request, pk=None):
        item = self.get_object()
        quantity = request.data.get("quantity")
        if quantity is None or int(quantity) < 1:
            return Response({"error": _('Количество должно быть >= 1')}, status=status.HTTP_400_BAD_REQUEST)
        item.quantity = int(quantity)
        item.save()
        serializer = self.get_serializer(item)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(detail=False, methods=["delete"], url_path="clear")
    def clear_cart(self, request):
        deleted_count, _ = ShopCartItem.objects.filter(user=request.user).delete()
        return Response({"deleted": deleted_count}, status=status.HTTP_204_NO_CONTENT)