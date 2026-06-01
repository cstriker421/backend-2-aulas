import django
import pytest

# Tells pytest-django which settings module to use.
# This is equivalent to setting DJANGO_SETTINGS_MODULE in pytest.ini,
# but lives here so the exercise folder is fully self-contained.
def pytest_configure(config):
    import django
    from django.conf import settings
    if not settings.configured:
        settings.configure(
            SECRET_KEY="test-secret-key-not-for-production",
            DATABASES={
                "default": {
                    "ENGINE": "django.db.backends.sqlite3",
                    "NAME": ":memory:",
                }
            },
            INSTALLED_APPS=[
                "django.contrib.contenttypes",
                "django.contrib.auth",
                "exercise",
            ],
            DEFAULT_AUTO_FIELD="django.db.models.BigAutoField",
        )