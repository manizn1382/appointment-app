from django.db import models


class Role(models.Model):

    name = models.CharField(max_length=256)
    description = models.TextField()

    class Meta:
        db_table = 'Role'
