#shop/wagtail_hooks.py
from wagtail import hooks
from wagtail.admin.menu import MenuItem
from django.urls import reverse


from django.utils.translation import gettext_lazy as _
@hooks.register("register_admin_menu_item")
def register_import_menu_item():
    return MenuItem(
        _('Импорт товаров'),
        reverse("import-products"),
        icon_name="upload",
        order=1000,
    )