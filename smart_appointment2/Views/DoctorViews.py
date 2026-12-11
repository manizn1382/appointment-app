from smart_appointment2.Serializer.Doctor import DoctorCreateSerializer, DoctorGetSerializer
from smart_appointment2.Model.Doctor import Doctor
from rest_framework.generics import RetrieveAPIView, CreateAPIView
from rest_framework.permissions import IsAuthenticated
from smart_appointment2.Permissions.Doctor import IsDoctor
from smart_appointment2.Permissions.User import IsAdminOrOwner
from rest_framework import status
from rest_framework.response import Response


class GetDoctor(RetrieveAPIView):
    serializer_class = DoctorGetSerializer
    queryset = Doctor.objects.all()
    permission_classes = [IsDoctor]
    lookup_field = "user_id"


class CreateDoctor(CreateAPIView):
    serializer_class = DoctorCreateSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"message": "doctor added successfully"}, status=status.HTTP_201_CREATED)
