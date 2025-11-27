from django.utils.translation import gettext_lazy as _
from django.urls import path
from .views import PaymePaymentView

urlpatterns = [
    path('payment/', PaymePaymentView.as_view(), name='payme_payment'),
]
