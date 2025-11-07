from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    mobile_number = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        unique=True,
        help_text='User mobile number used for contact',
    )

    def __str__(self) -> str:
        return self.username
