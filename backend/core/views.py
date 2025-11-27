from django.utils.translation import gettext_lazy as _
from django.http import JsonResponse
from django.utils import translation

def test_lang_view(request):
    """
    Отладочная вьюха, показывает текущий активный язык и cookie django_language
    """
    return JsonResponse({
        "active_language": translation.get_language(),
        "cookie": request.COOKIES.get("django_language")
    })
