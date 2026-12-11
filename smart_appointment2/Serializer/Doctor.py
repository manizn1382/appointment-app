from rest_framework.serializers import ModelSerializer
from smart_appointment2.Model.Doctor import Doctor
from rest_framework import serializers
from smart_appointment2.Serializer.User import UserSerializer
from smart_appointment2.Model.Profile import User


class DoctorCreateSerializer(ModelSerializer):

    class Meta:
        model = Doctor
        fields = ['medicalLicense', 'user']

    def validate(self, attrs):
        medicalLicense = attrs.get("medicalLicense")

        if not medicalLicense:
            raise serializers.ValidationError(
                "medicalLicense are required."
            )

        return attrs


class DoctorGetSerializer(ModelSerializer):
    user_id = serializers.CharField()
    user = UserSerializer()

    class Meta:
        model = Doctor
        fields = ['medicalLicense', 'user_id', 'user']

    def validate(self, attrs):
        user_id = attrs.get("user_id")

        if not user_id:
            raise serializers.ValidationError(
                "user_id are required."
            )

        if not User.objects.get(id=user_id):
            raise serializers.ValidationError(
                f"user with this id: {user_id} doesn't exist"
            )

        return attrs
