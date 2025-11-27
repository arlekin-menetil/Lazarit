from django.utils.translation import gettext_lazy as _
# marketing/urls.py
from rest_framework.routers import DefaultRouter
from django.urls import path, include
from marketing.views import CampaignViewSet, SegmentViewSet, MessageTemplateViewSet

router = DefaultRouter()
router.register(r'campaigns', CampaignViewSet)
router.register(r'segments', SegmentViewSet)
router.register(r'messages', MessageTemplateViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
