from django.utils.translation import gettext_lazy as _
from rest_framework import serializers

class PaymePaymentSerializer(serializers.Serializer):
    order_id = serializers.IntegerField()
    token = serializers.CharField()
