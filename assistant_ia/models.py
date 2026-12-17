from django.conf import settings
from django.db import models

from documents.models import Document


class Passage(models.Model):
    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name="passages")
    page = models.PositiveIntegerField(default=1)
    texte = models.TextField()

    def __str__(self):
        return f"{self.document.titre} (p. {self.page})"


class Echange(models.Model):
    SOURCES = [("documents", "Documents"), ("externe", "Externe"), ("aucune", "Aucune")]
    utilisateur = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )
    question = models.TextField()
    reponse = models.TextField()
    source = models.CharField(max_length=10, choices=SOURCES)
    date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date"]
        verbose_name = "échange"

    def __str__(self):
        return self.question[:60]