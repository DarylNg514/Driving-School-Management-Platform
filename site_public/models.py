from django.core.exceptions import ValidationError
from django.db import models


class Tarif(models.Model):
    """Une formation, un frais ou une fourniture, avec son prix."""

    class Type(models.TextChoices):
        FORMATION = "formation", "Formation"
        FRAIS = "frais", "Frais (inscription, dossier, déplacement...)"
        FOURNITURE = "fourniture", "Fourniture vendue à l'auto-école"

    type = models.CharField("catégorie", max_length=12, choices=Type.choices, default=Type.FORMATION)
    nom = models.CharField(max_length=150)
    description = models.CharField(
        max_length=255, blank=True,
        help_text="Petite précision affichée sous le nom (facultatif).",
    )
    prix = models.PositiveIntegerField(
        "prix (F CFA)", null=True, blank=True,
        help_text="Montant en francs CFA, sans espace (ex. 250000). Laissez vide s'il n'y a pas de montant fixe.",
    )
    unite_prix = models.CharField(
        "précision sur le prix", max_length=50, blank=True,
        help_text="Ex. : par heure (facultatif).",
    )
    mention_prix = models.CharField(
        "texte à la place du prix", max_length=100, blank=True,
        help_text="Remplace le montant. Ex. : 50 % de réduction (facultatif).",
    )
    duree = models.CharField(
        "durée", max_length=100, blank=True,
        help_text="Ex. : 60 jours (facultatif).",
    )
    a_la_une = models.BooleanField(
        "afficher sur l'accueil", default=False,
        help_text="Mise en avant sur la page d'accueil (3 recommandées).",
    )
    mise_en_valeur = models.BooleanField(
        "surligner dans le tableau", default=False,
        help_text="Utile pour une réduction ou une offre spéciale.",
    )
    ordre = models.PositiveIntegerField(default=0, help_text="Les petits nombres s'affichent en premier.")
    actif = models.BooleanField(default=True, help_text="Décochez pour masquer sans supprimer.")

    class Meta:
        ordering = ["ordre", "nom"]
        verbose_name = "formation ou tarif"
        verbose_name_plural = "formations et tarifs"

    def __str__(self):
        return self.nom

    def clean(self):
        if self.prix is None and not self.mention_prix:
            raise ValidationError("Indiquez un prix, ou un texte à afficher à la place du prix.")

    @property
    def montant(self):
        if self.mention_prix:
            return self.mention_prix
        if self.prix is not None:
            return f"{self.prix:,}".replace(",", "\u00a0") + "\u00a0F"
        return ""


class Service(models.Model):
    """Un service proposé par l'auto-école (affiché sur l'accueil)."""

    ICONES = [
        ("fa-car", "Voiture"),
        ("fa-motorcycle", "Moto"),
        ("fa-truck", "Camion"),
        ("fa-bus", "Bus"),
        ("fa-moon", "Nuit"),
        ("fa-shield-alt", "Sécurité"),
        ("fa-globe-africa", "International"),
        ("fa-file-alt", "Documents"),
        ("fa-id-card", "Carte"),
        ("fa-sync-alt", "Recyclage"),
        ("fa-book", "Livre, reliure"),
        ("fa-key", "Clé"),
        ("fa-print", "Imprimante"),
        ("fa-copy", "Photocopie"),
        ("fa-layer-group", "Plastification"),
        ("fa-file-import", "Scan"),
    ]

    nom = models.CharField(max_length=150)
    description = models.CharField(max_length=255, blank=True)
    icone = models.CharField("icône", max_length=30, choices=ICONES, default="fa-car")
    bureau = models.BooleanField(
        "service de bureau", default=False,
        help_text="Cochez pour photocopie, impression, scan, etc. (affichés en une ligne sous les services).",
    )
    ordre = models.PositiveIntegerField(default=0, help_text="Les petits nombres s'affichent en premier.")
    actif = models.BooleanField(default=True, help_text="Décochez pour masquer sans supprimer.")

    class Meta:
        ordering = ["ordre", "nom"]
        verbose_name = "service"
        verbose_name_plural = "services"

    def __str__(self):
        return self.nom
    
    

class Atout(models.Model):
    """Un point fort de l'auto-école (affiché sur l'accueil)."""

    ICONES = [
        ("fa-user-graduate", "Enseignants"),
        ("fa-car", "Véhicules"),
        ("fa-snowflake", "Climatisation"),
        ("fa-chalkboard", "Matériel de cours"),
        ("fa-moon", "Conduite de nuit"),
        ("fa-road", "Grands axes"),
        ("fa-shield-alt", "Sécurité"),
        ("fa-trophy", "Réussite"),
        ("fa-award", "Prix, récompense"),
        ("fa-check", "Autre"),
    ]

    texte = models.CharField(max_length=150)
    icone = models.CharField("icône", max_length=30, choices=ICONES, default="fa-check")
    ordre = models.PositiveIntegerField(default=0, help_text="Les petits nombres s'affichent en premier.")
    actif = models.BooleanField(default=True, help_text="Décochez pour masquer sans supprimer.")

    class Meta:
        ordering = ["ordre", "id"]
        verbose_name = "atout"
        verbose_name_plural = "atouts"

    def __str__(self):
        return self.texte