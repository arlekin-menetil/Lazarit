from django.utils.translation import gettext_lazy as _
from django.apps import AppConfig

class HomeConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'home'

    def ready(self):
        # Импортируем общий wagtail_admins (вместо старого home.wagtail_admin)
        import lazarit.wagtail_admins
