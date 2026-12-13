"""
URL configuration for smart_appointment2 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from smart_appointment2.Views.ClinicViews import ClinicActions
from smart_appointment2.Views.SpecialtyViews import SpecialtyActions
from smart_appointment2.Views.ClinicServiceViews import ClinicServiceActions
from smart_appointment2.Views.DoctorSpecialtyViews import DocSpecialtyActions
from smart_appointment2.Views.DoctorAvailabilityViews import DocAvailabilityActions
from smart_appointment2.Views.ClinicDoctorsViews import ClinicDocActions
from smart_appointment2.Views.TimeSlotViews import TimeSlotActions
from smart_appointment2.Views.AppointmentViews import AppointmentActions
from smart_appointment2.Views.PaymentViews import PayActions
from smart_appointment2.Views.Token import Login
from rest_framework.routers import DefaultRouter
from .Url.user import urlpatterns as userURL
from .Url.doctor import urlpatterns as doctorURL
from .Url.role import urlPatterns as roleURL



router = DefaultRouter()
router.register('clinic', ClinicActions, basename='clinic')
router.register('specialty', SpecialtyActions, basename='specialty')
router.register('clinicService', ClinicServiceActions, basename='clinicService')
router.register('doctorSpecialty', DocSpecialtyActions, basename='doctorSpecialty')
router.register('doctorAvailability', DocAvailabilityActions, basename='doctorAvailability')
router.register('clinicDoctors', ClinicDocActions, basename='clinicDoctors')
router.register('timeSlot', TimeSlotActions, basename='timeSlot')
router.register('appointmentService', AppointmentActions, basename='appointmentService')
router.register('paymentService', PayActions, basename='paymentService')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('user/', include(userURL)),
    path('doctor/', include(doctorURL)),
    path('role/', include(roleURL)),
    path('login/', Login.as_view(), name='login'),
]
