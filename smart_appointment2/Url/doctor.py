
from smart_appointment2.Views.DoctorViews import DeleteDoctor, GetDoctor, CreateDoctor, UpdateDoctor
from django.urls import path


urlpatterns = [
    path('create/', CreateDoctor.as_view(), name="createDoctor"),
    path('get/<int:user_id>/', GetDoctor.as_view(), name="getDoctor"),
    path('update/', UpdateDoctor.as_view(), name="updateDoctor"),
    path('delete/', DeleteDoctor.as_view(), name="deleteDoctor"),
]
