from rest_framework.serializers import ModelSerializer
from smart_appointment2.Model.Clinic import Clinic


class ClinicCreateSerializer(ModelSerializer):
    class Meta:
        model = Clinic
        fields = ['name', 'address', 'phoneNumber']


class ClinicGetSerializer(ModelSerializer):
    class Meta:
        model = Clinic
        fields = ['name', 'address', 'phoneNumber']



class ClinicUpdateSerializer(ModelSerializer):

    class Meta:
        model = Clinic
        fields = '__all__'

    def update(self, instance, validated_data):

        for k, v in validated_data.items():
            setattr(instance, k, v)

        instance.save()

        return instance
