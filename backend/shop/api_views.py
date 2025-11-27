import openpyxl
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from .models import Product, Category


from django.utils.translation import gettext_lazy as _
class UploadProductsExcelAPIView(APIView):
    """
    API для импорта товаров из Excel файла (.xlsx)
    """

    def post(self, request, *args, **kwargs):
        file = request.FILES.get("file")

        if not file:
            return Response({"error": _('Файл не найден.')}, status=status.HTTP_400_BAD_REQUEST)

        if not file.name.endswith(".xlsx"):
            return Response({"error": _('Поддерживаются только Excel (.xlsx) файлы.')},
                            status=status.HTTP_400_BAD_REQUEST)

        try:
            wb = openpyxl.load_workbook(file)
            sheet = wb.active
        except Exception as e:
            return Response({"error": f_('Ошибка при чтении файла: {str(e)}')},
                            status=status.HTTP_400_BAD_REQUEST)

        imported_count = 0

        # Предполагаем, что структура таблицы такая:
        # | Название | Описание | Цена | Категория |
        try:
            with transaction.atomic():
                for row in sheet.iter_rows(min_row=2, values_only=True):
                    name, description, price, category_name = row

                    if not name:
                        continue

                    category, _ = Category.objects.get_or_create(name=category_name or _('Без категории'))

                    Product.objects.create(
                        name=name,
                        description=description or "",
                        price=price or 0,
                        category=category
                    )
                    imported_count += 1

            return Response({"message": f_('Импортировано товаров: {imported_count}')}, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({"error": f_('Ошибка при импорте: {str(e)}')}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)