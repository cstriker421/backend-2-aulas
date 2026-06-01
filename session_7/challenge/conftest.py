import pytest

# Django settings configuration
def pytest_configure(config):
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
                "rest_framework",
                "challenge",
            ],
            ROOT_URLCONF="challenge.urls",
            DEFAULT_AUTO_FIELD="django.db.models.BigAutoField",
        )

# Reusable fixtures
@pytest.fixture                                                                     # Imports of Django/DRF modules are intentionally placed inside each fixture.
def api_client():                                                                   # Top-level imports would execute before pytest_configure() runs, causing DRF
    """A DRF APIClient instance — no auth required for these public endpoints."""   # to attempt reading Django settings before they have been configured.
    from rest_framework.test import APIClient
    return APIClient()

@pytest.fixture
def single_post(db):
    """Creates and returns one BlogPost."""
    from challenge.models import BlogPost
    return BlogPost.objects.create(
        title="Fixture Post",
        content="Content from a fixture.",
    )

@pytest.fixture
def multiple_posts(db):
    """Creates and returns a list of three BlogPosts."""
    from challenge.models import BlogPost
    from django.utils import timezone
    from datetime import timedelta
    posts = [
        BlogPost.objects.create(
            title=f"Post {i}",
            content=f"Content for post {i}.",
            published_date=timezone.now() - timedelta(days=i),
        )
        for i in range(1, 4)
    ]
    return posts