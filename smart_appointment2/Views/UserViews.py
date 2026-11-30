from smart_appointment2.Serializer.User import UserSerializer, UserUpdateSerializer
from rest_framework.generics import CreateAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView
from rest_framework.response import Response
from rest_framework import status
from smart_appointment2.Model.Profile import User
from smart_appointment2.Mixin.UserMixin import UserFindMixin


class CreateUser(CreateAPIView):
    serializer_class = UserSerializer


    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({
                "message": "User created successfully"
            }, status.HTTP_201_CREATED)

        return Response({"message": "Could not create the user"}, status.HTTP_400_BAD_REQUEST)


class GetUser(UserFindMixin, RetrieveAPIView):
    serializer_class = UserSerializer
    queryset = User.objects.all()

    def get(self, request, *args, **kwargs):
        user = self.userFindParam(request, "id")

        serializer = self.get_serializer(user)

        return Response({"message": serializer.data}, status=status.HTTP_200_OK)


class UpdateUser(UserFindMixin, UpdateAPIView):
    serializer_class = UserUpdateSerializer

    def put(self, request, *args, **kwargs):

        user = self.userFindField(request, "username")
        serializer = self.get_serializer(user, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"message": serializer.data}, status=status.HTTP_200_OK)


class DeleteUser(UserFindMixin, DestroyAPIView):

    def delete(self, request, *args, **kwargs):
        user = self.userFindParam(request, "id")
        user.delete()
        return Response({"message": "user deleted successfully"}, status=status.HTTP_200_OK)
