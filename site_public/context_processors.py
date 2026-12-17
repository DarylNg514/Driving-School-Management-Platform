"""Informations de l'Auto-École Bosco, disponibles dans tous les templates via {{ ECOLE.xxx }}."""


def ecole(request):
    return {
        "ECOLE": {
            "nom": "Auto-École Bosco",
            "slogan": "Votre réussite, notre priorité !",
            "presentation": (
                "Centre de haut niveau des nouvelles techniques de la formation "
                "en conduite automobile"
            ),
            "email": "autoecolebosco@yahoo.fr",
            "tel_1": "677 51 84 90",
            "tel_1_lien": "+237677518490",
            "tel_2": "696 55 43 90",
            "tel_2_lien": "+237696554390",
            "autres_tel": [],
            "agences": [
                {"nom": "Bonamoussadi", "lieu": "Carrefour Maçon", "ville": "Douala"},
                {"nom": "Beedi", "lieu": "Carrefour Haute Tension", "ville": "Douala"},
            ],
        }
    }