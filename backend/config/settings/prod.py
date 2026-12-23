import os

from .base import *  # noqa

DEBUG = False
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
if not os.environ.get("FIELD_ENCRYPTION_KEY"):
    raise RuntimeError("Production refuses to start without FIELD_ENCRYPTION_KEY.")
