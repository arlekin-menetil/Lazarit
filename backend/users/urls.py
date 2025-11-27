from django.utils.translation import gettext_lazy as _
from django.urls import path
from .views import (
    CurrentUserView,
    RegisterUserView,
)

urlpatterns = [
    # ===================== REST API =====================
    # Текущий пользователь
    path("me/", CurrentUserView.as_view(), name="current_user"),

    # Регистрация нового пользователя
    path("register/", RegisterUserView.as_view(), name="register_user"),
]
