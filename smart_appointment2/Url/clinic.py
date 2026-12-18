
from django.urls import path
from smart_appointment2.Views.ClinicViews import CreateClinic, UpdateClinic, DeleteClinic

urlPatterns = [
    path('create/', CreateClinic.as_view(), name="createClinic"),
    path('update/', UpdateClinic.as_view(), name="updateClinic"),
    path('delete/', DeleteClinic.as_view(), name="deleteClinic"),
]
