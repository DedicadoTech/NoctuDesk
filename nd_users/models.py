from django.db import models
from django.contrib.auth.models import AbstractUser


class NDUser(AbstractUser):
    USER_TYPES = (
    ('admin', 'Admin'),
    ('tech', 'Technician'),
    ('client', 'Client'),
    )

    type=models.CharField(max_length=10, choices=USER_TYPES, default='client')

    def __str__(self):
        return f"{self.username} ({self.type})"