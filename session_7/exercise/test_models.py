import pytest
from django.utils import timezone
from datetime import timedelta
from exercise.models import BlogPost

# Basic creation & retrieval
@pytest.mark.django_db
def test_blogpost_creation():
    """A BlogPost can be created and saved to the database."""
    post = BlogPost.objects.create(
        title="Hello World",
        content="My first blog post.",
    )
    assert post.pk is not None           # was saved
    assert post.title == "Hello World"
    assert post.content == "My first blog post."

@pytest.mark.django_db
def test_blogpost_retrieval():
    """A saved BlogPost can be fetched back from the database."""
    BlogPost.objects.create(title="Retrieve Me", content="Some content.")
    fetched = BlogPost.objects.get(title="Retrieve Me")
    assert fetched.content == "Some content."

@pytest.mark.django_db
def test_blogpost_str():
    """__str__ returns the post title."""
    post = BlogPost.objects.create(title="My Title", content="...")
    assert str(post) == "My Title"

# Method tests
@pytest.mark.django_db
def test_is_published_past_date():
    """A post with a past published_date should be considered published."""
    post = BlogPost.objects.create(
        title="Old Post",
        content="Content.",
        published_date=timezone.now() - timedelta(days=1),
    )
    assert post.is_published() is True

@pytest.mark.django_db
def test_is_published_future_date():
    """A post with a future published_date should NOT be considered published."""
    post = BlogPost.objects.create(
        title="Scheduled Post",
        content="Content.",
        published_date=timezone.now() + timedelta(days=7),
    )
    assert post.is_published() is False

@pytest.mark.django_db
def test_summary_truncates_long_content():
    """summary() returns only the first 100 characters by default."""
    long_content = "A" * 200
    post = BlogPost.objects.create(title="Long Post", content=long_content)
    assert len(post.summary()) == 100

@pytest.mark.django_db
def test_summary_custom_length():
    """summary() respects a custom length argument."""
    post = BlogPost.objects.create(title="Post", content="Hello, world!")
    assert post.summary(length=5) == "Hello"