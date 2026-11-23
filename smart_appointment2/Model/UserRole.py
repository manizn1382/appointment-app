from django.db import models
from django.conf import settings
from .Role import Role


class UserRole(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="user")
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name='role')

    class Meta:
        db_table = "userPermissions"
