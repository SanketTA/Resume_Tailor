from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):

    github = models.URLField(blank=True)

    linkedin = models.URLField(blank=True)

    career_knowledge = models.TextField(
        blank=True,
        help_text="Paste your complete professional information here."
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username