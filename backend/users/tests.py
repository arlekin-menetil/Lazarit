from django.utils.translation import gettext_lazy as _
#users/tests.py

from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import CustomUser

class UserTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user_data = {
            "username": "testuser",
            "email": "test@example.com",
            "phone_number": "1234567890",
            "password": "StrongPass123",
            "password2": "StrongPass123"
        }

    def test_register_user(self):
        response = self.client.post("/users/register/", self.user_data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(CustomUser.objects.filter(username="testuser").exists())

    def test_current_user(self):
        user = CustomUser.objects.create_user(username="user1", password="pass1234")
        self.client.force_authenticate(user=user)
        response = self.client.get("/users/me/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["username"], "user1")
