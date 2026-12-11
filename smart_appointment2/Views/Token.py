from rest_framework_simplejwt.views import TokenObtainPairView
from smart_appointment2.Serializer.Authentication import CustomTokenSerializer
from rest_framework.permissions import AllowAny


class Login(TokenObtainPairView):
    serializer_class = CustomTokenSerializer
    permission_classes = [AllowAny]
