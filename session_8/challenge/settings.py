import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Secret key - fallback only for local dev; always set in production!
SECRET_KEY = os.environ.get(
    "DJANGO_SECRET_KEY",
    "dev-only-insecure-key-change-me-in-production",
)

# Debug flag
DEBUG = os.environ.get("DJANGO_DEBUG", "true").lower() == "true"

# Allowed hosts
ALLOWED_HOSTS = os.environ.get("DJANGO_ALLOWED_HOSTS", "localhost 127.0.0.1").split()

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "core",
]

# Middleware (order matters!)
MIDDLEWARE = [
    # Sets security headers (HSTS, XSS filter, content-type sniff, etc.)
    "django.middleware.security.SecurityMiddleware",
    # Session management
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    # CSRF protection
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    # Clickjacking (X-Frame-Options: DENY)
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "secureapp.urls"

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

WSGI_APPLICATION = "secureapp.wsgi.application"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

STATIC_URL = "/static/"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# SESSION security
SESSION_ENGINE = "django.contrib.sessions.backends.db"      # server-side sessions
SESSION_COOKIE_HTTPONLY = True      # JS cannot access the session cookie
SESSION_COOKIE_SAMESITE = "Lax"     # mitigates CSRF via cross-site requests
SESSION_COOKIE_SECURE = not DEBUG   # HTTPS-only in production
SESSION_EXPIRE_AT_BROWSER_CLOSE = False
SESSION_COOKIE_AGE = 1800           # 30-minute sliding expiry

# HSTS (HTTP Strict Transport Security) production only
if not DEBUG:
    SECURE_HSTS_SECONDS = 31536000          # 1 year
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_HSTS_PRELOAD = True
    SECURE_SSL_REDIRECT = True              # Redirects HTTP → HTTPS

# Prevents MIME-type sniffing
SECURE_CONTENT_TYPE_NOSNIFF = True

# Legacy XSS filter header
SECURE_BROWSER_XSS_FILTER = True

# Denies framing from other origins
X_FRAME_OPTIONS = "DENY"