

from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from smart_appointment2.Model.UserRole import UserRole


class CustomTokenSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):

        token = super().get_token(user)

        token["username"] = user.username
        token["email"] = user.email
        token["is_active"] = user.is_active
        token["user_role"] = UserRole.objects.get(user_id=user.id).role.name

        return token
