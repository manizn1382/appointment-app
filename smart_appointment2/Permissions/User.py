
from rest_framework.permissions import BasePermission


class IsOwner(BasePermission):

    message = "only owner have permission to access this user."

    def has_object_permission(self, request, view, obj):
        return obj.pk == request.user.pk


class IsAdminOrOwner(BasePermission):

    message = "only Admin or Owner can perform this action"

    def has_object_permission(self, request, view, obj):
        return obj.pk == request.user.pk or request.user.is_staff == 1
