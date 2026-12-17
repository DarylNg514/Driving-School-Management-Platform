import math
import re
import unicodedata
from collections import Counter

MOTS_VIDES = {
    "les", "des", "une", "est", "que", "qui", "quoi", "pour", "dans", "sur", "avec",
    "pas", "par", "aux", "son", "ses", "mon", "mes", "ton", "tes", "nos", "vos",
    "leur", "leurs", "ces", "cet", "cette", "est", "sont", "etre", "avoir", "fait",
    "faire", "peut", "peuvent", "comment", "quel", "quelle", "quels", "quelles",
    "quand", "faut", "dois", "doit", "ainsi", "mais", "donc", "car", "entre", "vers",
    "sans", "sous", "plus", "moins", "tres", "aussi", "comme", "tout", "tous", "toute",
}


def _racine(mot):
    if len(mot) > 3 and mot.endswith(("s", "x")):
        return mot[:-1]
    return mot


def normaliser(texte):
    texte = unicodedata.normalize("NFD", texte.lower())
    texte = "".join(c for c in texte if unicodedata.category(c) != "Mn")
    mots = re.findall(r"[a-z0-9]+", texte)
    return [_racine(m) for m in mots if len(m) > 2 and m not in MOTS_VIDES]


def chercher(question, passages, k=5):
    """Classement BM25 des passages selon la question. Retourne les k meilleurs."""
    requete = set(normaliser(question))
    if not requete:
        return []

    docs = [(p, normaliser(p.texte)) for p in passages]
    n = len(docs)
    if n == 0:
        return []

    moyenne = sum(len(t) for _, t in docs) / n or 1
    frequence_doc = Counter()
    for _, t in docs:
        for mot in set(t):
            frequence_doc[mot] += 1

    k1, b = 1.5, 0.75
    resultats = []
    for passage, tokens in docs:
        freq = Counter(tokens)
        score = 0.0
        for mot in requete:
            if mot not in freq:
                continue
            idf = math.log(1 + (n - frequence_doc[mot] + 0.5) / (frequence_doc[mot] + 0.5))
            f = freq[mot]
            score += idf * f * (k1 + 1) / (f + k1 * (1 - b + b * len(tokens) / moyenne))
        if score > 0:
            resultats.append((score, passage))

    resultats.sort(key=lambda x: x[0], reverse=True)
    return [p for _, p in resultats[:k]]