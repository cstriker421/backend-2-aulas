import django
from django.conf import settings

settings.configure(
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
    SECRET_KEY="dev-only",
)
django.setup()

from django.test.utils import setup_test_environment
from django.db import connection

setup_test_environment()

# Creates tables
with connection.schema_editor() as schema_editor:
    from exercise.models import BlogPost
    schema_editor.create_model(BlogPost)

# Smoke test
post = BlogPost.objects.create(title="Hello from Giulio", content="It works!")
print(f"Created:    {post}")
print(f"Published:  {post.is_published()}")
print(f"Summary:    {post.summary(length=20)!r}")
print(f"Total posts in DB: {BlogPost.objects.count()}")