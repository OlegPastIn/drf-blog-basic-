from django.urls import path

from .views import (CategoryDetailView, CategoryListCreateView,
                    TagListCreateView, TagDetailView, PostListCreateView, PostDetailView)
from ..comments.views import ListCreateCommentAPIView

urlpatterns = [
    path('categories/', CategoryListCreateView.as_view()),
    path('categories/<uuid:uuid>/', CategoryDetailView.as_view()),
    path('tags/', TagListCreateView.as_view()),
    path('tags/<uuid:uuid>/', TagDetailView.as_view()),
    path('posts/', PostListCreateView.as_view()),
    path('posts/<uuid:uuid>/', PostDetailView.as_view()),
    path('posts/<uuid:uuid>/comments/', ListCreateCommentAPIView.as_view()),
]
