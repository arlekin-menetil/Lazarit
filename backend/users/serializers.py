from rest_framework import serializers
from .models import CustomUser
from django.contrib.auth.password_validation import validate_password

from django.utils.translation import gettext_lazy as _
# ---------------------------
# Сериализатор для регистрации пользователя
# ---------------------------
class RegisterUserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)
    is_courier = serializers.BooleanField(default=False)

    class Meta:
        model = CustomUser
        fields = ("username", "email", "phone_number", "password", "password2", "is_courier")

    def validate(self, attrs):
        if attrs["password"] != attrs["password2"]:
            raise serializers.ValidationError({"password": _('Пароли не совпадают')})
        return attrs

    def create(self, validated_data):
        password = validated_data.pop("password")
        validated_data.pop("password2")
        is_courier = validated_data.pop("is_courier", False)
        user = CustomUser.objects.create(
            **validated_data,
            is_courier=is_courier
        )
        user.set_password(password)
        user.save()
        return user


# ---------------------------
# Сериализатор для отображения информации о пользователе
# ---------------------------
class CustomUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ["id", "username", "email", "phone_number", "is_courier", "is_superuser"]