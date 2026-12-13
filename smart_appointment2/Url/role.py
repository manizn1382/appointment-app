from django.urls import path
from smart_appointment2.Views.Role import CreateRole

urlPatterns = [
    path('create/', CreateRole.as_view(), name="createRole"),
]
