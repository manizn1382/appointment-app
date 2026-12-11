from rest_framework.permissions import BasePermission
from smart_appointment2.Model.Role import Role


class IsDoctor(BasePermission):

    message = "only Doctors can perform this action"

    def has_permission(self, request, view):
        return request.auth.get("user_role") == Role.RoleChoices.DOCTOR
