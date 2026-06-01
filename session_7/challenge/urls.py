from django.urls import path
from challenge.views import BlogPostListView, BlogPostDetailView

urlpatterns = [
    path("api/blogposts/", BlogPostListView.as_view(), name="blogpost-list"),
    path("api/blogposts/<int:pk>/", BlogPostDetailView.as_view(), name="blogpost-detail"),
]