from django.urls import path
from smart_appointment2.Views.SpecialtyViews import CreateSpecialty


urlPatterns = [
    path('create/', CreateSpecialty.as_view(), name="createSpecialty")
]
