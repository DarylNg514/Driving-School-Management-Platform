import re

from pypdf import PdfReader

from documents.models import Document

from .models import Passage

TAILLE = 180          # mots par passage
CHEVAUCHEMENT = 40    # mots communs entre deux passages


def decouper(texte):
    mots = texte.split()
    pas = TAILLE - CHEVAUCHEMENT
    for i in range(0, len(mots), pas):
        morceau = " ".join(mots[i:i + TAILLE])
        if len(morceau) > 40:
            yield morceau
        if i + TAILLE >= len(mots):
            break


def indexer_document(doc):
    """Extrait le texte du PDF et le stocke en passages. Retourne le nombre de passages."""
    doc.passages.all().delete()
    nombre = 0

    if doc.fichier and doc.fichier.name.lower().endswith(".pdf"):
        try:
            lecteur = PdfReader(doc.fichier.path)
            passages = []
            for numero, page in enumerate(lecteur.pages, start=1):
                texte = re.sub(r"\s+", " ", page.extract_text() or "").strip()
                for morceau in decouper(texte):
                    passages.append(Passage(document=doc, page=numero, texte=morceau))
            Passage.objects.bulk_create(passages)
            nombre = len(passages)
        except Exception:
            nombre = 0

    Document.objects.filter(pk=doc.pk).update(indexe=nombre > 0)
    return nombre