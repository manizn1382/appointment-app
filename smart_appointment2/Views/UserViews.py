from smart_appointment2.Serializer.User import UserSerializer, UserUpdateSerializer
from rest_framework.generics import CreateAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from smart_appointment2.Model.Profile import User
from smart_appointment2.Mixin.UserMixin import UserFindMixin
from smart_appointment2.Permissions.User import IsAdminOrOwner


class CreateUser(CreateAPIView):
    serializer_class = UserSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({
                "message": "User created successfully"
            }, status.HTTP_201_CREATED)

        return Response({"message": "Could not create the user"}, status.HTTP_400_BAD_REQUEST)


class GetUser(RetrieveAPIView):
    serializer_class = UserSerializer
    queryset = User.objects.all()
    permission_classes = [IsAuthenticated, IsAdminOrOwner]
    lookup_field = "id"


class UpdateUser(UserFindMixin, UpdateAPIView):
    serializer_class = UserUpdateSerializer
    permission_classes = [IsAuthenticated, IsAdminOrOwner]

    def get_object(self):
        user = self.FindByField(self.request, "username")

        self.check_object_permissions(self.request, user)

        return user


class DeleteUser(UserFindMixin, DestroyAPIView):
    permission_classes = [IsAuthenticated, IsAdminOrOwner]

    def get_object(self):
        user = self.FindByParam(self.request, "id")
        self.check_object_permissions(self.request, user)
        return user

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()

        return Response(
            {"message": "User deleted successfully"},
            status=status.HTTP_200_OK
        )