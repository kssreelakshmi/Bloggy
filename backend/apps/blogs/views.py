from django.shortcuts import render
from rest_framework import generics
from .models import Blog
from .serializers import BlogReadSerializer
from .filters import BlogFilter

# Create your views here.
class PublicBlogListView(generics.ListAPIView):
    queryset = Blog.objects.filter(status="published")
    serializer_class = BlogReadSerializer
    filterset_class = BlogFilter
