from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views import View
from django.views.generic import ListView
from django.contrib.auth import get_user_model
from django.template.loader import render_to_string
from django.db.models import Q

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework import generics, status

from .serializers import RegisterUserSerializer

from django.utils.translation import gettext_lazy as _

User = get_user_model()


# =====================================================
# 🔹 REST API: Текущий пользователь
# =====================================================
class CurrentUserView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        return Response({
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "is_courier": getattr(user, "is_courier", False),
            "is_staff": user.is_staff,
            "is_superuser": user.is_superuser,
        })


# =====================================================
# 🔹 REST API: Регистрация нового пользователя
# =====================================================
class RegisterUserView(generics.CreateAPIView):
    serializer_class = RegisterUserSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response({
            "success": True,
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
            }
        }, status=status.HTTP_201_CREATED)


# =====================================================
# 🔹 Wagtail Admin: Список пользователей
# =====================================================
class UsersListView(ListView):
    model = User
    template_name = "users/all_users.html"
    context_object_name = "users"

    def get_queryset(self):
        queryset = User.objects.all().order_by("-date_joined")
        search_query = self.request.GET.get("q", "").strip()
        role_filter = self.request.GET.get("role", "")

        if search_query:
            queryset = queryset.filter(
                Q(username__icontains=search_query) |
                Q(email__icontains=search_query) |
                Q(first_name__icontains=search_query) |
                Q(last_name__icontains=search_query)
            )

        if role_filter:
            if role_filter == "admin":
                queryset = queryset.filter(is_superuser=True)
            elif role_filter == "courier":
                queryset = queryset.filter(is_courier=True)
            elif role_filter == "user":
                queryset = queryset.filter(is_superuser=False, is_courier=False)

        return queryset

    def get(self, request, *args, **kwargs):
        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            users = self.get_queryset()
            html = render_to_string(
                "users/partials/users_table_rows.html",
                {"users": users},
                request=request
            )
            return JsonResponse({"html": html})
        return super().get(request, *args, **kwargs)


# =====================================================
# 🔹 Wagtail Admin: Добавление пользователя
# =====================================================
class UserAddView(View):
    def get(self, request):
        return render(request, "users/user_form.html", {"form_mode": "add"})

    def post(self, request):
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "").strip()
        first_name = request.POST.get("first_name", "").strip()
        last_name = request.POST.get("last_name", "").strip()
        is_courier = request.POST.get("is_courier") == "true"
        is_staff = request.POST.get("is_staff") == "true"

        if not username or not email or not password:
            return JsonResponse({
                "success": False,
                "error": _('Заполните все обязательные поля.')
            })

        if User.objects.filter(username=username).exists():
            return JsonResponse({
                "success": False,
                "error": _('Пользователь с таким именем уже существует.')
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
        )
        user.is_courier = is_courier
        user.is_staff = is_staff
        user.save()

        return JsonResponse({"success": True, "user_id": user.id})


# =====================================================
# 🔹 Wagtail Admin: Редактирование пользователя
# =====================================================
class UserEditView(View):
    def get(self, request, pk):
        user = get_object_or_404(User, pk=pk)
        return render(
            request,
            "users/user_form.html",
            {"user": user, "form_mode": "edit"}
        )

    def post(self, request, pk):
        user = get_object_or_404(User, pk=pk)
        user.username = request.POST.get("username", user.username).strip()
        user.email = request.POST.get("email", user.email).strip()
        user.first_name = request.POST.get("first_name", user.first_name).strip()
        user.last_name = request.POST.get("last_name", user.last_name).strip()
        user.is_courier = request.POST.get("is_courier") == "true"
        user.is_staff = request.POST.get("is_staff") == "true"
        user.save()
        return JsonResponse({"success": True})


# =====================================================
# 🔹 Wagtail Admin: Удаление пользователя
# =====================================================
class UserDeleteView(View):
    def get(self, request, pk):
        """
        Отображает страницу подтверждения перед удалением пользователя.
        """
        user = get_object_or_404(User, pk=pk)
        return render(request, "users/delete_confirm.html", {"user": user})

    def post(self, request, pk):
        """
        Выполняет удаление пользователя после подтверждения.
        """
        user = get_object_or_404(User, pk=pk)
        user.delete()
        return JsonResponse({"success": True})
