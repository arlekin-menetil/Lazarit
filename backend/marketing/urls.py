from django.utils.translation import gettext_lazy as _
from rest_framework.routers import DefaultRouter
from .views import CampaignViewSet, SegmentViewSet, MessageTemplateViewSet, CampaignLogViewSet

router = DefaultRouter()
router.register(r"campaigns", CampaignViewSet)
router.register(r"segments", SegmentViewSet)
router.register(r"templates", MessageTemplateViewSet)
router.register(r"logs", CampaignLogViewSet)

urlpatterns = router.urls
