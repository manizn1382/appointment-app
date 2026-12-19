from smart_appointment2.Serializer.Clinic import ClinicGetSerializer, ClinicCreateSerializer, ClinicUpdateSerializer
from rest_framework.generics import ListAPIView, CreateAPIView, DestroyAPIView, UpdateAPIView, RetrieveAPIView
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from smart_appointment2.Permissions.User import IsAdminOrOwner
from smart_appointment2.Mixin.ClinicMixin import ClinicFindMixin
from rest_framework.response import Response
from rest_framework import status
from smart_appointment2.Model.Clinic import Clinic


class CreateClinic(CreateAPIView):
    permission_classes = [IsAuthenticated, IsAdminUser]
    serializer_class = ClinicCreateSerializer

    def post(self, request, *args, **kwargs):
        serializer = super().get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"message": "Clinic created successfully"}, status=status.HTTP_201_CREATED)


class DeleteClinic(ClinicFindMixin, DestroyAPIView):
    permission_classes = [IsAuthenticated, IsAdminOrOwner]

    def get_object(self):
        clinic = self.FindByParam(self.request, "id")
        self.check_object_permissions(self.request, clinic)
        return clinic

    def destroy(self, request, *args, **kwargs):
        clinic = self.get_object()
        clinic.delete()
        return Response({"message": "clinic deleted successfully"}, status=status.HTTP_200_OK)


class UpdateClinic(ClinicFindMixin, UpdateAPIView):
    serializer_class = ClinicUpdateSerializer
    permission_classes = [IsAuthenticated, IsAdminOrOwner]
    queryset = Clinic.objects.all()

    def get_object(self):
        clinic = self.FindByField(self.request, "id")
        self.check_object_permissions(self.request, clinic)
        return clinic


class GetClinic(RetrieveAPIView):
    serializer_class = ClinicGetSerializer
    permission_classes = [IsAuthenticated]
    queryset = Clinic.objects.all()
    lookup_field = "id"


class GetListClinic(ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = ClinicGetSerializer
    queryset = Clinic.objects.all()



