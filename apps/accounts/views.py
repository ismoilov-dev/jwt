from django.shortcuts import render
from rest_framework.generics import CreateAPIView, RetrieveAPIView, RetrieveUpdateAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from drf_spectacular.utils import extend_schema
from rest_framework.parsers import FormParser, MultiPartParser

from .models import CustomUser
from .serializers import RegisterSerializers, LoginSerializers, UserSerializers


class RegisterCreateApiView(CreateAPIView):
    permission_classes = [AllowAny]
    @extend_schema(request=RegisterSerializers, responses=RegisterSerializers)
    def post(self, request, *args, **kwargs):
        serializers = RegisterSerializers(data=request.data)
        if serializers.is_valid():
            serializers.save()
            return Response({'message': 'User yaraldi!'}, status=201)
        return Response(serializers.errors)

class LoginView(CreateAPIView):
    permission_classes = [AllowAny]
    @extend_schema(request=LoginSerializers, responses=LoginSerializers)
    def post(self, request):
        serializers = LoginSerializers(data=request.data)
        if serializers.is_valid():
            username = serializers.validated_data['username']
            password = serializers.validated_data['password']

            user = authenticate(username=username, password=password)
            refresh = RefreshToken.for_user(user)
            if user is not None: # user mavjud bulsa
                return Response({
                    'message': 'Login success',
                    'access_token': str(refresh.access_token),
                    'refresh_token': str(refresh),
                })
            return Response(serializers.errors)
        return Response(serializers.errors)

class UserListApiView(RetrieveUpdateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = UserSerializers
    permission_classes = [IsAuthenticated]
    parser_classes = [FormParser, MultiPartParser]
    

    def get_object(self):
        return self.request.user