
from smart_appointment2.Views.UserViews import CreateUser, GetUser, UpdateUser, DeleteUser
from django.urls import path


urlpatterns = [
    path('create/', CreateUser.as_view(), name="createUser"),
    path('get/<int:id>/', GetUser.as_view(), name="getUser"),
    path('update/', UpdateUser.as_view(), name="updateUser"),
    path('delete/', DeleteUser.as_view(), name="deleteUser"),
]
