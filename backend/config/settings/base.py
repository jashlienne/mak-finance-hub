import os
from pathlib import Path

import dj_database_url
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR.parent / ".env")

SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]
DEBUG = False
ALLOWED_HOSTS = os.environ.get("DJANGO_ALLOWED_HOSTS", "localhost").split(",")

PLATFORM_APPS = ["apps.platform.core", "apps.platform.accounts", "apps.platform.audit"]
FINANCE_APPS = [f"apps.finance.{name}" for name in (
    "hub", "partners", "orders", "payments", "wallet", "reconciliation", "ledger", "approvals",
    "payouts", "refunds", "expenses", "commission", "reports", "notifications",
)]
INSTALLED_APPS = [
    "django.contrib.admin", "django.contrib.auth", "django.contrib.contenttypes",
    "django.contrib.sessions", "django.contrib.messages", "django.contrib.staticfiles",
    "rest_framework", *PLATFORM_APPS, *FINANCE_APPS,
]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
]
ROOT_URLCONF = "config.urls"
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates", "DIRS": [], "APP_DIRS": True,
    "OPTIONS": {"context_processors": [
        "django.template.context_processors.request", "django.contrib.auth.context_processors.auth",
        "django.contrib.messages.context_processors.messages"]},
}]
WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"
AUTH_USER_MODEL = "accounts.User"
DATABASES = {"default": dj_database_url.config(env="DATABASE_URL", conn_max_age=60)}
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
TIME_ZONE = "Asia/Kuala_Lumpur"
USE_TZ = True
STATIC_URL = "static/"

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": ["rest_framework.authentication.SessionAuthentication"],
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticated"],
    "EXCEPTION_HANDLER": "apps.platform.core.api.exceptions.domain_exception_handler",
    "COERCE_DECIMAL_TO_STRING": True,          # money travels as strings, never floats
    "DEFAULT_THROTTLE_RATES": {"login": "10/min"},
}

FINANCE_COMMISSION_RATE = os.environ.get("FINANCE_COMMISSION_RATE", "0.10")   # moves to a Settings table later
FINANCE_MDR_RATE = os.environ.get("FINANCE_MDR_RATE", "0.012")
FINANCE_WALLET_LOW_BALANCE = os.environ.get("FINANCE_WALLET_LOW_BALANCE", "200.00")
