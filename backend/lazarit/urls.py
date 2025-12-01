# lazarit/urls.py
from django.utils.translation import gettext_lazy as _
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns
from django.contrib import admin
from django.urls import path, include
from wagtail import urls as wagtail_urls
from wagtail.admin import urls as wagtailadmin_urls
from wagtail.documents import urls as wagtaildocs_urls
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

# ===============================
# 🔌 API (без языков)
# ===============================
api_urlpatterns = [
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),

    path("api/users/", include("users.urls")),
    path("api/chat/", include("chat.urls")),
    path("api/shop/", include("shop.urls")),
    path("api/orders/", include("orders.urls")),
    path("api/marketing/", include("marketing.urls")),
    path("api/notifications/", include("notifications.urls")),
    path("api/payme/", include("payme_integration.urls")),
]

# ===============================
# ⚙️ Админка (вне i18n) — важно!
# ===============================
admin_urlpatterns = [
    path("django-admin/", admin.site.urls),           # стандартная админка Django
    path("admin/", include(wagtailadmin_urls)),       # Wagtail admin (вне i18n!)
    path("documents/", include(wagtaildocs_urls)),    # Документы Wagtail (вне i18n)
]

# ===============================
# 🌍 I18N для публичной части сайта
# ===============================
i18n_urlpatterns = i18n_patterns(
    path("i18n/", include("django.conf.urls.i18n")),  # смена языка
    # публичные (локализованные) маршруты
    path("", include(wagtail_urls)),                  # CMS страницы (локализованы)
    prefix_default_language=True,
)

# ===============================
# 🧩 Собираем все urlpatterns
# ===============================
urlpatterns = api_urlpatterns + admin_urlpatterns + i18n_urlpatterns

# ===============================
# 🧱 Static / Media (только в DEBUG)
# ===============================
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
