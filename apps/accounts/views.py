from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status

from apps.accounts.serializers import CreateUserSerializer


class RegisterAPIView(APIView):
    serializer_class = CreateUserSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data={'message': 'Success.'}, status=status.HTTP_201_CREATED)

