from django.utils.translation import gettext_lazy as _
# notifications/views.py
from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Notification, NotificationTemplate, NotificationGroup
from .serializers import NotificationSerializer
from django.contrib.auth import get_user_model

User = get_user_model()

# ====== Список всех уведомлений пользователя ======
class NotificationListView(generics.ListAPIView):
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user).order_by("-created_at")


# ====== Список непрочитанных уведомлений ======
class UnreadNotificationsView(generics.ListAPIView):
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user, is_read=False).order_by("-created_at")


# ====== Детальный просмотр уведомления ======
class NotificationDetailView(generics.RetrieveAPIView):
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)


# ====== Пометить как прочитанное ======
class MarkAsReadView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        try:
            notification = Notification.objects.get(pk=pk, user=request.user)
        except Notification.DoesNotExist:
            return Response({"error": _('Уведомление не найдено')}, status=404)

        notification.is_read = True
        notification.save()
        return Response({"status": "ok", "message": _('Уведомление прочитано')})


# ====== Пометить все как прочитанные ======
class MarkAllAsReadView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        updated_count = Notification.objects.filter(user=request.user, is_read=False).update(is_read=True)
        return Response({"status": "ok", "message": f_('Помечено {updated_count} уведомлений')})


# ====== Удаление уведомления ======
class NotificationDeleteView(generics.DestroyAPIView):
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)


# ====== Массовая рассылка по шаблону ======
class NotificationTemplateSendView(APIView):
    """
    Отправка уведомлений по шаблону.
    Параметры:
    - template_id: ID NotificationTemplate
    - group_id (опционально): ID NotificationGroup
    - user_ids (опционально): список конкретных пользователей
    """
    permission_classes = [permissions.IsAdminUser]

    def post(self, request):
        template_id = request.data.get("template_id")
        group_id = request.data.get("group_id")
        user_ids = request.data.get("user_ids", [])

        try:
            template = NotificationTemplate.objects.get(pk=template_id)
        except NotificationTemplate.DoesNotExist:
            return Response({"error": _('Шаблон не найден')}, status=404)

        users = []

        if template.send_to_all:
            users = User.objects.all()
        elif group_id:
            try:
                group = NotificationGroup.objects.get(pk=group_id)
                users = group.users.all()
            except NotificationGroup.DoesNotExist:
                return Response({"error": _('Группа не найдена')}, status=404)
        elif user_ids:
            users = User.objects.filter(id__in=user_ids)
        else:
            return Response({"error": _('Нет получателей для уведомления')}, status=400)

        count = template.send(users=users)
        return Response({"status": "ok", "message": f_('Уведомления отправлены {count} пользователям')})