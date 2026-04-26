from django.urls import path

from .views import DetailCommentAPIView

urlpatterns = [

    path('comment/<uuid:uuid>/', DetailCommentAPIView.as_view()),
]
