from smart_appointment2.Serializer.Doctor import DoctorUpdateSerializer, DoctorCreateSerializer, DoctorGetSerializer
from smart_appointment2.Model.Doctor import Doctor
from rest_framework.generics import DestroyAPIView, RetrieveAPIView, CreateAPIView, UpdateAPIView
from rest_framework.permissions import IsAuthenticated
from smart_appointment2.Permissions.User import IsAdminOrOwner
from rest_framework import status
from rest_framework.response import Response
from smart_appointment2.Mixin.DoctorMixin import DoctorFindMixin
from smart_appointment2.Mixin.UserRoleMixin import UserRoleMixin
from smart_appointment2.Model.Role import Role
from django.db import transaction
from django.db import connection


class GetDoctor(RetrieveAPIView):
    serializer_class = DoctorGetSerializer
    queryset = Doctor.objects.all()
    permission_classes = [IsAuthenticated, IsAdminOrOwner]
    lookup_field = "user_id"


class CreateDoctor(UserRoleMixin, CreateAPIView):
    serializer_class = DoctorCreateSerializer
    permission_classes = [IsAuthenticated, IsAdminOrOwner]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        self.assignRole(RoleName=Role.RoleChoices.DOCTOR, UserId=request.data.get('user'))
        return Response({"message": "doctor added successfully"}, status=status.HTTP_201_CREATED)



class UpdateDoctor(DoctorFindMixin, UpdateAPIView):
    serializer_class = DoctorUpdateSerializer
    permission_classes = [IsAuthenticated, IsAdminOrOwner]
    queryset = Doctor.objects.all()

    def get_object(self):
        doctor = self.FindByField(self.request, "user_id")
        self.check_object_permissions(self.request, doctor)
        return doctor


class DeleteDoctor(UserRoleMixin, DoctorFindMixin, DestroyAPIView):
    permission_classes = [IsAuthenticated, IsAdminOrOwner]

    def get_object(self):
        doctor = self.FindByParam(self.request, "user_id")
        self.check_object_permissions(self.request, doctor)
        return doctor


    def destroy(self, request, *args, **kwargs):
        print(DeleteDoctor.mro())
        doctor = self.get_object()
        self.deleteRole(Role.RoleChoices.DOCTOR, doctor.user_id)
        return Response({"message": "doctor deleted successfully"}, status=status.HTTP_200_OK)
