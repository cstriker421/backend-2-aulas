from django.db import models
from django.utils import timezone

class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    published_date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.title

    def is_published(self):
        """Returns True if the post's published_date is in the past or present."""
        return self.published_date <= timezone.now()

    def summary(self, length=100):
        """Returns a truncated version of the content."""
        return self.content[:length]