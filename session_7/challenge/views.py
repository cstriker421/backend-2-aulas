from rest_framework import generics
from challenge.models import BlogPost
from challenge.serializers import BlogPostSerializer

class BlogPostListView(generics.ListCreateAPIView):
    """
    GET  /api/blogposts/  — list all blog posts
    POST /api/blogposts/  — create a new blog post
    """
    queryset = BlogPost.objects.all().order_by("-published_date")
    serializer_class = BlogPostSerializer

class BlogPostDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/blogposts/<id>/  — retrieve a single post
    PUT    /api/blogposts/<id>/  — full update
    PATCH  /api/blogposts/<id>/  — partial update
    DELETE /api/blogposts/<id>/  — delete
    """
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer