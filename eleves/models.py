from django.conf import settings
from django.db import models


class Eleve(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profil_eleve",
    )
    telephone = models.CharField(max_length=20, blank=True)
    date_naissance = models.DateField(null=True, blank=True)
    type_permis = models.CharField(max_length=10, default="B")
    date_inscription = models.DateField(auto_now_add=True)
    actif = models.BooleanField(default=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username