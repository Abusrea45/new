from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models.functions import Lower


class User(AbstractUser):
    class Role(models.TextChoices):
        USER = 'user', 'User'
        ADMIN = 'admin', 'Administrator'

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=10, choices=Role.choices, default=Role.USER)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                Lower('username'),
                name='unique_user_username_ci',
                violation_error_message='That username is already in use.',
            ),
            models.UniqueConstraint(
                Lower('email'),
                name='unique_user_email_ci',
                violation_error_message='An account with this email already exists.',
            ),
        ]

    def __str__(self):
        return self.username
