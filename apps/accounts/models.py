from django.contrib.auth.models import AbstractUser
from django.db import models

from apps.role.models import Role


class User(AbstractUser):
    mobile = models.CharField(max_length=15, blank=True)
    role = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        db_table = "sos_user"
        verbose_name = "User"
        verbose_name_plural = "Users"

    def __str__(self):
        return self.username
