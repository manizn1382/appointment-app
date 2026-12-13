from rest_framework.generics import CreateAPIView
from smart_appointment2.Serializer.Role import CreateRoleSerializer
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from rest_framework import status


class CreateRole(CreateAPIView):

    serializer_class = CreateRoleSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]

    def post(self, request, *args, **kwargs):
        serializer = super().get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"message": "Role Created successfully"}, status=status.HTTP_201_CREATED)
