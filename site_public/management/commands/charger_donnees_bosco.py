from django.core.management.base import BaseCommand

from site_public.models import Atout, Service, Tarif

TARIFS = [
    # type, nom, description, prix, unite, mention, duree, a_la_une, surligne, ordre
    ("formation", "Formation classique", "Code et conduite, jusqu'à l'examen", None, "", "Prix abordable", "60 jours", True, False, 1),
    ("formation", "Recyclage", "Remise à niveau", None, "", "Prix abordable", "10 jours", True, False, 2),
    ("formation", "Conduite de nuit", "", 10000, "par heure", "", "séances de 45 minutes", True, False, 3),
    ("formation", "Élèves et étudiants", "Sur présentation d'une pièce justificative", None, "", "50 % de réduction", "60 jours", False, True, 4),
    ("frais", "Inscription", "", 5000, "", "", "", False, False, 1),
    ("frais", "Inscription en ligne", "", 5000, "", "", "", False, False, 2),
    ("frais", "Frais de dossier d'examen", "À régler avec le dossier, un mois avant l'examen", 25000, "", "", "", False, False, 3),
    ("frais", "Supplément de déplacement", "Cours à domicile ou au bureau", 10000, "", "", "", False, False, 4),
    ("fourniture", "Fascicule", "", 5000, "", "", "", False, False, 1),
    ("fourniture", "Code de la route", "", 10000, "", "", "", False, False, 2),
    ("fourniture", "Fiche de suivi de la formation", "", 1000, "", "", "", False, False, 3),
]

SERVICES = [
    # nom, description, icône, bureau, ordre
    ("Formation à la conduite", "Toutes catégories : A, B, C, D, E, F, G, T. Permis international.", "fa-car", False, 1),
    ("Recyclage", "Remise à niveau en 10 jours.", "fa-sync-alt", False, 2),
    ("Titres de transport", "Carte grise, licence de transport, carte bleue.", "fa-file-alt", False, 3),
    ("Secrétariat bureautique", "Photocopie, scanner, demi-photos couleur.", "fa-print", False, 4),
]

ATOUTS = [
    # texte, icône, ordre
    ("Enseignants qualifiés et diplômés", "fa-user-graduate", 1),
    ("Véhicules neufs", "fa-car", 2),
    ("Salles de classe climatisées", "fa-snowflake", 3),
    ("Matériel didactique adéquat", "fa-chalkboard", 4),
    ("Conduite de nuit", "fa-moon", 5),
    ("Conduite sur les grands axes routiers", "fa-road", 6),
    ("Conduite défensive", "fa-shield-alt", 7),
    ("100 % de réussite aux examens du permis", "fa-trophy", 8),
    ("Prix de l'excellence chaque année", "fa-award", 9),
]


class Command(BaseCommand):
    help = "Remplit les tarifs, services et atouts de départ (uniquement si les tables sont vides)."

    def handle(self, *args, **options):
        if Tarif.objects.exists():
            self.stdout.write("Tarifs déjà présents : rien à faire.")
        else:
            for t, nom, desc, prix, unite, mention, duree, une, surligne, ordre in TARIFS:
                Tarif.objects.create(
                    type=t, nom=nom, description=desc, prix=prix, unite_prix=unite,
                    mention_prix=mention, duree=duree, a_la_une=une,
                    mise_en_valeur=surligne, ordre=ordre,
                )
            self.stdout.write(self.style.SUCCESS(f"{len(TARIFS)} tarifs créés."))

        if Service.objects.exists():
            self.stdout.write("Services déjà présents : rien à faire.")
        else:
            for nom, desc, icone, bureau, ordre in SERVICES:
                Service.objects.create(nom=nom, description=desc, icone=icone, bureau=bureau, ordre=ordre)
            self.stdout.write(self.style.SUCCESS(f"{len(SERVICES)} services créés."))

        if Atout.objects.exists():
            self.stdout.write("Atouts déjà présents : rien à faire.")
        else:
            for texte, icone, ordre in ATOUTS:
                Atout.objects.create(texte=texte, icone=icone, ordre=ordre)
            self.stdout.write(self.style.SUCCESS(f"{len(ATOUTS)} atouts créés."))