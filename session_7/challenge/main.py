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
        "rest_framework",
        "challenge",
    ],
    ROOT_URLCONF="challenge.urls",
    DEFAULT_AUTO_FIELD="django.db.models.BigAutoField",
    SECRET_KEY="dev-only",
)
django.setup()

from django.test.utils import setup_test_environment
from django.db import connection
from django.test import RequestFactory

setup_test_environment()

# Creates tables
with connection.schema_editor() as schema_editor:
    from challenge.models import BlogPost
    schema_editor.create_model(BlogPost)

# Seeds some posts
BlogPost.objects.create(title="First Post", content="Hello world.")
BlogPost.objects.create(title="Second Post", content="More content.")

# Hits the list view directly via RequestFactory (no server needed)
from challenge.views import BlogPostListView

factory = RequestFactory()
request = factory.get("/api/blogposts/")
view = BlogPostListView.as_view()
response = view(request)
response.accepted_renderer = __import__("rest_framework").renderers.JSONRenderer()
response.accepted_media_type = "application/json"
response.renderer_context = {}
response.render()

import json
data = json.loads(response.content)
print(f"Status code : {response.status_code}")
print(f"Posts returned: {len(data)}")
for post in data:
    print(f"  [{post['id']}] {post['title']}")