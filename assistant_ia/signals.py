from django.db.models.signals import post_save
from django.dispatch import receiver

from documents.models import Document

from .indexation import indexer_document


@receiver(post_save, sender=Document)
def indexer_apres_enregistrement(sender, instance, **kwargs):
    indexer_document(instance)