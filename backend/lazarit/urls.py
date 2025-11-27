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
# 🌍 I18N + ADMIN + WAGTAIL
# ===============================
i18n_urlpatterns = i18n_patterns(
    path("i18n/", include("django.conf.urls.i18n")),  # смена языка
    path("django-admin/", admin.site.urls),           # стандартная админка Django
    path("admin/", include(wagtailadmin_urls)),       # Wagtail admin
    path("documents/", include(wagtaildocs_urls)),    # Документы Wagtail
    path("", include(wagtail_urls)),                  # CMS страницы
    prefix_default_language=True,                    # ❗️ключевой момент
)

# ===============================
# ⚙️ Объединяем
# ===============================
urlpatterns = api_urlpatterns + i18n_urlpatterns

# ===============================
# 🧱 Static / Media
# ===============================
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
