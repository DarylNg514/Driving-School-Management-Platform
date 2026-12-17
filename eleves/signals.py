from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Eleve

User = get_user_model()


@receiver(post_save, sender=User)
def creer_profil_eleve(sender, instance, **kwargs):
    if instance.role == User.Role.ELEVE:
        Eleve.objects.get_or_create(user=instance)