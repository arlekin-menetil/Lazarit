from django.utils.translation import gettext_lazy as _
from django.apps import AppConfig


class PaymeIntegrationConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'payme_integration'
