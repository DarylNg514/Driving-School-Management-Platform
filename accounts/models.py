from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "admin", "Administrateur"
        ELEVE = "eleve", "Élève"

    role = models.CharField(max_length=10, choices=Role.choices, default=Role.ELEVE)

    @property
    def est_eleve(self):
        return self.role == self.Role.ELEVE

    def save(self, *args, **kwargs):
        if self.is_superuser:
            self.role = self.Role.ADMIN
        super().save(*args, **kwargs)