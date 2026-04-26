from django.urls import path
from rest_framework_simplejwt.views import (TokenObtainPairView, TokenVerifyView,
                                            TokenRefreshView)

from .views import RegisterAPIView

urlpatterns = [
    path('', RegisterAPIView.as_view(), name='register'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/verify/', TokenVerifyView.as_view(), name='token_verify'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
