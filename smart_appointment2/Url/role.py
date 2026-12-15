from django.urls import path
from smart_appointment2.Views.Role import CreateRole, DeleteRole

urlPatterns = [
    path('create/', CreateRole.as_view(), name="createRole"),
    path('delete/', DeleteRole.as_view(), name="deleteRole"),
]
