from django.db import models


class Role(models.Model):

    class RoleChoices(models.TextChoices):
        DOCTOR = 'doctor', 'Doctor'
        PATIENT = 'patient', 'Patient'
        CLINIC_MANAGER = 'clinicManager', 'Clinic Manager'
        SYS_ADMIN = 'systemAdmin', 'System Admin'

    name = models.CharField(max_length=256, choices=RoleChoices.choices, unique=True)
    description = models.TextField()

    class Meta:
        db_table = 'Role'
