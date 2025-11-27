from django.utils.translation import gettext_lazy as _
#notify/urls.py
from django.urls import path
from .views import (
    NotificationListView,
    UnreadNotificationsView,
    NotificationDetailView,
    MarkAsReadView,
    MarkAllAsReadView,
    NotificationDeleteView,
    NotificationTemplateSendView,  # новый
)

urlpatterns = [
    path("", NotificationListView.as_view(), name="notifications-list"),  # все уведомления
    path("unread/", UnreadNotificationsView.as_view(), name="notifications-unread"),  # непрочитанные
    path("<int:pk>/", NotificationDetailView.as_view(), name="notifications-detail"),  # детально
    path("<int:pk>/read/", MarkAsReadView.as_view(), name="notifications-mark-read"),  # прочитать одно
    path("read-all/", MarkAllAsReadView.as_view(), name="notifications-mark-all-read"),  # прочитать все
    path("<int:pk>/delete/", NotificationDeleteView.as_view(), name="notifications-delete"),  # удалить
    path("send-template/", NotificationTemplateSendView.as_view(), name="notifications-send-template"),  # массовая рассылка
]
