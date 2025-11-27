from django.utils.translation import gettext_lazy as _
from django.contrib import admin
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.urls import path
import tablib
from .models import Product
from import_export import resources

# Ресурс для импорта/экспорта
class ProductResource(resources.ModelResource):
    class Meta:
        model = Product
        fields = (
            "id",
            "category_id",
            "name",
            "slug",
            "sku",
            "price",
            "discount_price",
            "stock",
            "is_active",
            "is_popular",
            "created_at",
        )

# Админка
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "stock", "is_active", "is_popular", "created_at")
    list_filter = ("is_active", "is_popular", "category")
    search_fields = ("name", "description")

    resource_class = ProductResource

    change_list_template = "admin/shop/product_changelist.html"

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path("export-excel/", self.export_excel_view, name="product_export_excel"),
            path("import-excel/", self.import_excel_modal, name="product_import_excel_modal"),
        ]
        return custom_urls + urls

    # Экспорт Excel
    def export_excel_view(self, request):
        dataset = self.resource_class().export()
        response = HttpResponse(
            dataset.xlsx,
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        response["Content-Disposition"] = 'attachment; filename="products.xlsx"'
        return response

    # Импорт Excel
    def import_excel_modal(self, request):
        if request.method == "POST" and request.FILES.get("file"):
            file = request.FILES["file"]
            data = tablib.Dataset().load(file.read(), format='xlsx')

            for row in data.dict:
                Product.objects.create(
                    category_id=row.get("category_id"),
                    name=row.get("name"),
                    slug=row.get("slug"),
                    sku=row.get("sku"),
                    price=row.get("price", 0),
                    discount_price=row.get("discount_price", 0),
                    stock=row.get("stock", 0),
                    is_active=row.get("is_active", True),
                    is_popular=row.get("is_popular", False),
                )

            return JsonResponse({"step": "success", "message": "✅ Товары успешно импортированы!"})

        return render(request, "shop/import_excel_modal.html")
