from django.utils.translation import gettext_lazy as _
from django.conf import settings

DEBUG = settings.PAYME_SETTINGS['DEBUG']

AUTHORIZATION_PAY = {
    'X-Auth': settings.PAYME_SETTINGS['MERCHANT_ID']
    + ':' + settings.PAYME_SETTINGS.get('SECRET_KEY', '')
}

TEST_URL = 'https://checkout.test.paycom.uz/api/'
PRO_URL = 'https://checkout.paycom.uz/api/'
URL = TEST_URL if DEBUG else PRO_URL
