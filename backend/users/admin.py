from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

from django.utils.translation import gettext_lazy as _
@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ("username", "email", "is_courier", "is_staff", "is_active")
    list_filter = ("is_courier", "is_staff", "is_active")
    fieldsets = (
        (None, {"fields": ("username", "password")}),
        (_('Личная информация'), {"fields": ("first_name", "last_name", "email", "phone_number", "address", "profile_image")}),
        (_('Права доступа'), {"fields": ("is_active", "is_staff", "is_superuser", "is_courier", "groups", "user_permissions")}),
        (_('Даты'), {"fields": ("last_login", "date_joined")}),
    )
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("username", "email", "password1", "password2", "is_staff", "is_superuser", "is_courier", "is_active"),
        }),
    )
    search_fields = ("username", "email", "phone_number")
    ordering = ("username",)