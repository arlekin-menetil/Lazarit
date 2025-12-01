from django import template
from django.utils.translation import gettext as _

register = template.Library()

TRANSLATIONS = {
    "Reordered under 'Root'": _("Перемещено под корень"),
    "Edited": _("Отредактировано"),
    "Draft saved": _("Черновик сохранён"),
    "Page": _("Страница"),
    "Site": _("Сайт"),
}

@register.filter
def translate_action(text):
    return TRANSLATIONS.get(text, text)
