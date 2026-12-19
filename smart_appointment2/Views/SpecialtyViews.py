from smart_appointment2.Serializer.Specialty import SpecialtyCreateSerializer
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from rest_framework import status



class CreateSpecialty(CreateAPIView):
    serializer_class = SpecialtyCreateSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]

    def post(self, request, *args, **kwargs):
        serializer = super().get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"message": "specialty created successfully"}, status=status.HTTP_201_CREATED)

