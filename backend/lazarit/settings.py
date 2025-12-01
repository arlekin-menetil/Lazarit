import os
from pathlib import Path
from dotenv import load_dotenv
from django.utils.translation import gettext_lazy as _
import firebase_admin
from firebase_admin import credentials

# ======================
# BASE DIR
# ======================
BASE_DIR = Path(__file__).resolve().parent.parent

# ======================
# Load .env
# ======================
ENV = os.getenv("ENV", "dev")  # dev или prod
dotenv_path = BASE_DIR / f".env.{ENV}"

if dotenv_path.exists():
    load_dotenv(dotenv_path)
    print(f"✅ Загружен {dotenv_path}")
else:
    print(f"⚠️ {dotenv_path} не найден, используем системные переменные")

# ======================
# SECURITY
# ======================
SECRET_KEY = os.getenv("SECRET_KEY", "unsafe-secret-key")
DEBUG = os.getenv("DEBUG", "True") == "True"
ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "127.0.0.1,localhost").split(",")

# ======================
# INSTALLED APPS
# ======================
INSTALLED_APPS = [
    # Django
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Third-party
    "rest_framework",
    "corsheaders",
    "django_filters",
    "drf_spectacular",
    "wagtail.contrib.routable_page",
    "wagtail.contrib.redirects",
    "wagtail.embeds",
    "wagtail.sites",
    "wagtail.users",
    "wagtail.snippets",
    "wagtail.documents",
    "wagtail.images",
    "wagtail.search",
    "wagtail.admin",
    "wagtail",
    "modelcluster",
    "taggit",
    "wagtail_modeladmin",

    # Celery / Redis
    "django_celery_beat",
    "django_celery_results",

    # Мультиязычность
    "countries_plus",
    "languages_plus",

    # Custom apps
    "users",
    "shop.apps.ShopConfig",
    "orders",
    "notifications",
    "marketing",
    "payme_integration",
    "chat",
    "home",
    "core",
]

if DEBUG:
    INSTALLED_APPS += ["django_extensions"]

# ======================
# MIDDLEWARE
# ======================
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.common.CommonMiddleware",              # 👈 важно
    "django.middleware.locale.LocaleMiddleware",              # 👈 теперь после CommonMiddleware
    "lazarit.settings.force_admin_language",                  # 👈 активирует язык по cookie
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "wagtail.contrib.redirects.middleware.RedirectMiddleware",
]

# ======================
# URLS / WSGI / ASGI
# ======================
ROOT_URLCONF = "lazarit.urls"
WSGI_APPLICATION = "lazarit.wsgi.application"
ASGI_APPLICATION = "lazarit.asgi.application"

# ======================
# TEMPLATES
# ======================
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# ======================
# DATABASE
# ======================
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.getenv("DB_NAME"),
        "USER": os.getenv("DB_USER"),
        "PASSWORD": os.getenv("DB_PASSWORD"),
        "HOST": os.getenv("DB_HOST"),
        "PORT": os.getenv("DB_PORT", "5432"),
    }
}

# ======================
# AUTH
# ======================
AUTH_USER_MODEL = "users.CustomUser"

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# ======================
# LANGUAGES / I18N
# ======================
USE_I18N = True
USE_L10N = True
USE_TZ = True
TIME_ZONE = "Asia/Tashkent"

LANGUAGE_CODE = "ru"  # 👈 базовый язык сайта и админки

LANGUAGES = [
    ("ru", _("Русский")),
    ("uz", _("O‘zbekcha")),
    ("en", _("English")),
]

LOCALE_PATHS = [BASE_DIR / "locale"]

LANGUAGE_COOKIE_NAME = "django_language"
LANGUAGE_COOKIE_AGE = 365 * 24 * 60 * 60
LANGUAGE_COOKIE_PATH = "/"
LANGUAGE_COOKIE_HTTPONLY = False
LANGUAGE_COOKIE_SAMESITE = "Lax"

# ======================
# WAGTAIL I18N
# ======================
WAGTAIL_I18N_ENABLED = True
WAGTAIL_CONTENT_LANGUAGES = LANGUAGES
WAGTAILADMIN_BASE_URL = "http://localhost:8000"
WAGTAIL_SITE_NAME = "Lazarit"
WAGTAILADMIN_LANGUAGES = [
    {"code": "ru", "label": "Русский"},
    {"code": "uz", "label": "O‘zbekcha"},
    {"code": "en", "label": "English"},
]



# ======================
# STATIC & MEDIA
# ======================
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_DIRS = [BASE_DIR / "static"]

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

# ======================
# CORS / CSRF
# ======================
CORS_ALLOW_ALL_ORIGINS = True
CSRF_TRUSTED_ORIGINS = ["http://127.0.0.1:8000", "http://localhost:8000"]
CSRF_COOKIE_SAMESITE = "Lax"
CSRF_COOKIE_SECURE = False
SESSION_COOKIE_SAMESITE = "Lax"
SESSION_COOKIE_SECURE = False

# ======================
# DEFAULT PK
# ======================
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ======================
# REST FRAMEWORK
# ======================
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.SessionAuthentication",
        "rest_framework.authentication.TokenAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticatedOrReadOnly",
    ],
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
}

# ======================
# CELERY
# ======================
CELERY_BROKER_URL = os.getenv("REDIS_URL")
CELERY_RESULT_BACKEND = os.getenv("REDIS_URL")
CELERY_ACCEPT_CONTENT = ["json"]
CELERY_TASK_SERIALIZER = "json"
CELERY_RESULT_SERIALIZER = "json"
CELERY_TIMEZONE = TIME_ZONE

# ======================
# EMAIL
# ======================
EMAIL_BACKEND = os.getenv("EMAIL_BACKEND")
EMAIL_HOST = os.getenv("EMAIL_HOST")
EMAIL_PORT = int(os.getenv("EMAIL_PORT", 587))
EMAIL_USE_TLS = os.getenv("EMAIL_USE_TLS", "True") == "True"
EMAIL_HOST_USER = os.getenv("EMAIL_HOST_USER")
EMAIL_HOST_PASSWORD = os.getenv("EMAIL_HOST_PASSWORD")
DEFAULT_FROM_EMAIL = os.getenv("DEFAULT_FROM_EMAIL", EMAIL_HOST_USER)

# ======================
# FIREBASE
# ======================
firebase_path = os.getenv("FIREBASE_CREDENTIALS")
FIREBASE_CREDENTIALS = None

if firebase_path:
    firebase_path = Path(firebase_path)
    if not firebase_path.is_absolute():
        firebase_path = BASE_DIR / firebase_path

    if firebase_path.exists():
        FIREBASE_CREDENTIALS = str(firebase_path)
        try:
            cred = credentials.Certificate(FIREBASE_CREDENTIALS)
            firebase_admin.initialize_app(cred)
            print("✅ Firebase Admin SDK успешно инициализирован")
        except Exception as e:
            print(f"⚠️ Ошибка при инициализации Firebase: {e}")
    else:
        print(f"⚠️ Firebase credentials файл не найден: {firebase_path}")
else:
    print("⚠️ Путь к Firebase credentials не задан в .env")

# ======================
# PAYME
# ======================
PAYME_SETTINGS = {
    "DEBUG": os.getenv("PAYME_DEBUG", "True") == "True",
    "MERCHANT_ID": os.getenv("PAYME_ID", ""),
    "SECRET_KEY": os.getenv("PAYME_SECRET_KEY", ""),
    "ACCOUNTS": {
        "KEY": os.getenv("PAYME_ACCOUNT_KEY", "order_id"),
    },
    "CALLBACK_URL": os.getenv("PAYME_CALLBACK_URL", "http://localhost:8000/api/payme/callback/"),
}

# ======================
# MAX UPLOAD SIZE
# ======================
DATA_UPLOAD_MAX_MEMORY_SIZE = 50 * 1024 * 1024
FILE_UPLOAD_MAX_MEMORY_SIZE = 50 * 1024 * 1024

# ======================
# FORCE ADMIN LANGUAGE MIDDLEWARE
# ======================
from django.utils import translation

def force_admin_language(get_response):
    """
    Активирует язык админки на основе django_language cookie.
    Если cookie задан — активирует соответствующий язык для Wagtail и Django Admin.
    """
    def middleware(request):
        lang = request.COOKIES.get("django_language")
        print("🌐 LANGUAGE COOKIE =", lang)
        if lang:
            translation.activate(lang)
            request.LANGUAGE_CODE = lang
            print("✅ Активирован язык:", translation.get_language())
            print("🌍 [HOOK] Активирован язык в админке:", lang)
        else:
            print("⚠️ Язык не найден в cookie — используется язык по умолчанию:", translation.get_language())

        response = get_response(request)
        return response

    return middleware
