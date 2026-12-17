from rest_framework.serializers import ModelSerializer
from smart_appointment2.Model.Doctor import Doctor
from rest_framework import serializers
from smart_appointment2.Serializer.User import UserSerializer
from smart_appointment2.Model.Profile import User
from smart_appointment2.Model.Role import Role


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

        try:
            Role.objects.get(name=Role.RoleChoices.DOCTOR)
        except Role.DoesNotExist:
            raise serializers.ValidationError(
                "Doctor Role Doesn't exist"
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

        try:
            Role.objects.get(name=Role.RoleChoices.DOCTOR)
        except Role.DoesNotExist:
            raise serializers.ValidationError(
                "Doctor Role Doesn't exist"
            )

        return attrs


class DoctorUpdateSerializer (ModelSerializer):

    user_id = serializers.CharField(write_only=True)

    class Meta:
        model = Doctor
        fields = ['bio', 'medicalLicense', 'user_id']


    def validate(self, attrs):
        License = attrs.get('medicalLicense')
        user_id = attrs.get('user_id')

        if not user_id or not License:
            raise serializers.ValidationError(
                'bio and License are required.'
            )

        try:
            Role.objects.get(name=Role.RoleChoices.DOCTOR)
        except Role.DoesNotExist:
            raise serializers.ValidationError(
                "Doctor Role Doesn't exist"
            )

        return attrs

    def update(self, instance, validated_data):

        validated_data.pop('user_id')

        for k, v in validated_data.items():
            setattr(instance, k, v)

        instance.save()

        return instance
