from rest_framework.serializers import ModelSerializer
from smart_appointment2.Model.Profile import User
from rest_framework import serializers


class UserSerializer(ModelSerializer):
    password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ['username', 'password', 'email']

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class UserUpdateSerializer(ModelSerializer):
    password = serializers.CharField(write_only=True, required=False)
    old_password = serializers.CharField(write_only=True, required=False)

    class Meta:
        model = User
        fields = ['username', 'password', 'first_name', 'last_name', 'old_password']

    def validate(self, attrs):
        if attrs.get('password'):
            old_password = attrs.get('old_password')
            if not self.instance.check_password(old_password):
                raise serializers.ValidationError(
                    "current password and old password doesn't equal"
                )

        return attrs

    def update(self, instance, validated_data):


        password = validated_data.pop('password', None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        if password:
            instance.set_password(password)

        instance.save()

        return instance
