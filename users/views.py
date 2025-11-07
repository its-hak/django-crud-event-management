from django.contrib.auth import get_user_model
from rest_framework import generics, permissions
from .serializers import SignupSerializer, UserSerializer

User = get_user_model()

class SignupView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = SignupSerializer
    permission_classes = [permissions.AllowAny]
