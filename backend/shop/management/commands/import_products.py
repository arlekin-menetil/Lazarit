import os
from django.core.management.base import BaseCommand
from shop.models import Product, Category
from django.core.files import File
import openpyxl
from django.conf import settings

from django.utils.translation import gettext_lazy as _
class Command(BaseCommand):
    help = _('Импорт товаров из Excel')

    def add_arguments(self, parser):
        parser.add_argument('excel_file', type=str, help=_('Путь к Excel-файлу'))
        parser.add_argument('--image_dir', type=str, default='products_import', help=_('Папка с изображениями внутри media'))

    def handle(self, *args, **options):
        excel_file = options['excel_file']
        image_dir = os.path.join(settings.MEDIA_ROOT, options['image_dir'])

        wb = openpyxl.load_workbook(excel_file)
        sheet = wb.active

        for row in sheet.iter_rows(min_row=2, values_only=True):
            name, sku, category_name, price, discount_price, stock, description, image_filename = row

            category, _ = Category.objects.get_or_create(name=category_name)

            product = Product(
                category=category,
                name=name,
                sku=sku,
                price=price,
                discount_price=discount_price if discount_price else None,
                stock=stock,
                description=description
            )

            if image_filename:
                image_path = os.path.join(image_dir, image_filename)
                if os.path.exists(image_path):
                    with open(image_path, 'rb') as f:
                        product.image.save(image_filename, File(f), save=False)
                else:
                    self.stdout.write(self.style.WARNING(f_('Изображение не найдено: {image_filename}')))

            product.save()
            self.stdout.write(self.style.SUCCESS(f_('Импортирован: {product.name}')))

        self.stdout.write(self.style.SUCCESS(_('Импорт завершен!')))