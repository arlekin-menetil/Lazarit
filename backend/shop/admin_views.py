from django.shortcuts import render, redirect
from django.contrib import messages
from django.urls import reverse
from .api_views import UploadProductsExcelAPIView
from django.core.files.uploadedfile import InMemoryUploadedFile


from django.utils.translation import gettext_lazy as _
def import_products(request):
    """
    Импорт товаров через админку (вкладка «Импорт Excel»)
    """
    if request.method == "POST" and request.FILES.get("file"):
        # Используем тот же API класс, чтобы не дублировать логику
        api_view = UploadProductsExcelAPIView()
        response = api_view.post(request)

        if response.status_code == 200:
            messages.success(request, response.data.get("message", _('Импорт успешно выполнен')))
        else:
            messages.error(request, response.data.get("error", _('Ошибка при импорте')))

        return redirect(reverse("wagtailadmin_home"))

    return render(request, "shop/import_products.html")