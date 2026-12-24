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

    @property
    def acces_documents(self):
        return self.is_active and (
            self.is_superuser or (self.is_staff and self.role == self.Role.ADMIN)
            or (self.est_eleve and getattr(self, "profil_eleve", None) and self.profil_eleve.actif)
        )

    def save(self, *args, **kwargs):
        if self.is_superuser:
            self.role = self.Role.ADMIN
        super().save(*args, **kwargs)