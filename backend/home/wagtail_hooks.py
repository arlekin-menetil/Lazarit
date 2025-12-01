from wagtail import hooks
from django.utils import translation


# Принудительная активация языка на всех админ-страницах Wagtail
@hooks.register("construct_main_menu")
def force_admin_language_menu(request, menu_items):
    lang = request.COOKIES.get("django_language")
    if lang:
        translation.activate(lang)
        request.LANGUAGE_CODE = lang


# Применяется к большинству админ-вью
@hooks.register("construct_settings_menu")
def force_admin_language_settings(request, menu_items):
    lang = request.COOKIES.get("django_language")
    if lang:
        translation.activate(lang)
        request.LANGUAGE_CODE = lang


# Применяется к отчетам (в том числе site history)
@hooks.register("construct_reports_menu")
def force_admin_language_reports(request, menu_items):
    lang = request.COOKIES.get("django_language")
    if lang:
        translation.activate(lang)
        request.LANGUAGE_CODE = lang


# Применяется к страницам
@hooks.register("before_serve_page")
def force_admin_language_pages(request, page):
    lang = request.COOKIES.get("django_language")
    if lang:
        translation.activate(lang)
        request.LANGUAGE_CODE = lang
