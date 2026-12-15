from rest_framework.generics import CreateAPIView, DestroyAPIView
from smart_appointment2.Serializer.Role import CreateRoleSerializer
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from rest_framework import status
from smart_appointment2.Mixin.RoleMixin import RoleFindMixin
from smart_appointment2.Model.Doctor import Doctor
from smart_appointment2.Model.Role import Role


def activeRole(roleName: str) -> None:
    match roleName:
        case Role.RoleChoices.DOCTOR: Doctor.objects.all().update(is_active=True)


def deactivateRole(roleName: str) -> None:
    match roleName:
        case Role.RoleChoices.DOCTOR: Doctor.objects.all().update(is_active=False)


class CreateRole(CreateAPIView):
    serializer_class = CreateRoleSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]

    def post(self, request, *args, **kwargs):
        serializer = super().get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        activeRole(request.data.get("name"))
        return Response({"message": "Role Created successfully"}, status=status.HTTP_201_CREATED)


class DeleteRole(RoleFindMixin, DestroyAPIView):
    permission_classes = [IsAuthenticated, IsAdminUser]

    def destroy(self, request, *args, **kwargs):
        role = self.FindByParam(request, "name")
        role.delete()
        deactivateRole(role.name)
        return Response({"message": "role deleted successfully"}, status=status.HTTP_200_OK)
