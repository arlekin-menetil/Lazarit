# lazarit/celery.py
from __future__ import absolute_import, unicode_literals
from django.utils.translation import gettext_lazy as _
import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "lazarit.settings")

app = Celery("lazarit")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()
