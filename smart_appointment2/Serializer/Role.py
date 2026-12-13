from rest_framework.serializers import ModelSerializer
from smart_appointment2.Model.Role import Role


class CreateRoleSerializer(ModelSerializer):

    class Meta:
        model = Role
        fields = '__all__'
