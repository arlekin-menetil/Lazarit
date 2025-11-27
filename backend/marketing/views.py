from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from marketing.models import Campaign, Segment, MessageTemplate, CampaignLog
from marketing.serializers import (
    CampaignSerializer,
    SegmentSerializer,
    MessageTemplateSerializer,
    CampaignLogSerializer,
)
from marketing.tasks import send_campaign_task
from django.utils.translation import gettext_lazy as _


class SegmentViewSet(viewsets.ModelViewSet):
    """Управление сегментами пользователей."""
    queryset = Segment.objects.all()
    serializer_class = SegmentSerializer


class MessageTemplateViewSet(viewsets.ModelViewSet):
    """Управление шаблонами сообщений для рассылок."""
    queryset = MessageTemplate.objects.all()
    serializer_class = MessageTemplateSerializer


class CampaignViewSet(viewsets.ModelViewSet):
    """Управление маркетинговыми кампаниями."""
    queryset = Campaign.objects.all()
    serializer_class = CampaignSerializer

    @action(detail=True, methods=["post"])
    def send(self, request, pk=None):
        """Отправляет выбранную кампанию пользователям."""
        campaign = self.get_object()
        send_campaign_task.delay(campaign.id)
        return Response({"status": _("Кампания запущена")}, status=status.HTTP_200_OK)

    @action(detail=True, methods=["get"])
    def recipients(self, request, pk=None):
        """Возвращает список пользователей, участвующих в кампании."""
        campaign = self.get_object()
        users = []
        for segment in campaign.segments.all():
            users.extend(segment.users.all())
        usernames = list({u.username for u in users})
        return Response({"recipients": usernames})


class CampaignLogViewSet(viewsets.ModelViewSet):
    """Просмотр и управление логами кампаний."""
    queryset = CampaignLog.objects.all().select_related("campaign", "user")
    serializer_class = CampaignLogSerializer
