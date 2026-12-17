import re
import sys
from pathlib import Path

if len(sys.argv) < 2:
    sys.exit("Usage : python convertir_template.py CHEMIN_DU_TEMPLATE")

SRC = Path(sys.argv[1])
DEST = Path("templates/site_public")
DEST.mkdir(parents=True, exist_ok=True)

# fichier du template -> nom de la page Django
PAGES = {
    "index": "accueil",
    "about": "a_propos",
    "courses": "cours",
    "team": "equipe",
    "testimonial": "temoignages",
    "appointment": "rendez_vous",
    "contact": "contact",
}
TITRES = {
    "accueil": "Accueil",
    "a_propos": "À propos",
    "cours": "Nos cours",
    "equipe": "Notre équipe",
    "temoignages": "Témoignages",
    "rendez_vous": "Rendez-vous",
    "contact": "Contact",
}

DEBUT = "<!-- Navbar End -->"
FIN = "<!-- Footer Start -->"


def remplacer_img(m):
    return f"{m.group(1)}=\"{{% static 'img/{m.group(2)}' %}}\""


for fichier, nom in PAGES.items():
    chemin = SRC / f"{fichier}.html"
    if not chemin.exists():
        print(f"[!] Introuvable : {chemin}")
        continue

    html = chemin.read_text(encoding="utf-8")
    debut, fin = html.find(DEBUT), html.find(FIN)
    if debut == -1 or fin == -1:
        print(f"[!] Repères non trouvés dans {fichier}.html")
        continue

    corps = html[debut + len(DEBUT):fin]

    # images : src="img/xxx.jpg" -> {% static 'img/xxx.jpg' %}
    corps = re.sub(r'(src)="img/([^"]+)"', remplacer_img, corps)

    # liens internes : href="about.html" -> {% url 'a_propos' %}
    for f, n in PAGES.items():
        corps = corps.replace(f'href="{f}.html"', f"href=\"{{% url '{n}' %}}\"")

    sortie = (
        "{% extends 'base.html' %}\n"
        "{% load static %}\n"
        f"{{% block title %}}{TITRES[nom]} - Auto-école Bosco{{% endblock %}}\n"
        "{% block content %}"
        f"{corps}"
        "{% endblock %}\n"
    )
    (DEST / f"{nom}.html").write_text(sortie, encoding="utf-8")
    print(f"[ok] {fichier}.html -> templates/site_public/{nom}.html")