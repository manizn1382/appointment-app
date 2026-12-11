
from smart_appointment2.Views.DoctorViews import GetDoctor, CreateDoctor
from django.urls import path


urlpatterns = [
    path('create/', CreateDoctor.as_view(), name="createDoctor"),
    path('get/<int:user_id>/', GetDoctor.as_view(), name="getDoctor"),
]
