from django.utils.translation import gettext_lazy as _
from django.utils import translation
from wagtail import hooks


@hooks.register("construct_main_menu")
def force_admin_language(request, menu_items):
    lang = request.COOKIES.get("django_language")
    if lang:
        translation.activate(lang)
        request.LANGUAGE_CODE = lang
        print(f"🌍 [HOOK] Активирован язык в админке: {lang}")
