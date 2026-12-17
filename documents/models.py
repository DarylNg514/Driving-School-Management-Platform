from django.db import models


class Categorie(models.Model):
    nom = models.CharField(max_length=100)
    ordre = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordre", "nom"]
        verbose_name = "catégorie"

    def __str__(self):
        return self.nom


class Document(models.Model):
    titre = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    fichier = models.FileField(upload_to="documents/")
    categorie = models.ForeignKey(
        Categorie, null=True, blank=True, on_delete=models.SET_NULL
    )
    public = models.BooleanField(
        default=False,
        help_text="Coché : visible par les visiteurs. Sinon réservé aux élèves connectés.",
    )
    date_ajout = models.DateTimeField(auto_now_add=True)
    indexe = models.BooleanField(default=False, editable=False)  # servira pour l'IA

    def __str__(self):
        return self.titre