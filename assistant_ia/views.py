import json
import logging

from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .models import Echange, Passage
from .recherche import chercher
from .service import ia_configuree, poser_question

logger = logging.getLogger(__name__)

LIMITE_VISITEUR = 5
LIMITE_ELEVE = 40


def _limite(request):
    return LIMITE_ELEVE if request.user.is_authenticated else LIMITE_VISITEUR


def _utilises(request):
    aujourdhui = str(timezone.localdate())
    if request.session.get("ia_date") != aujourdhui:
        request.session["ia_date"] = aujourdhui
        request.session["ia_n"] = 0
    return request.session["ia_n"]


def page(request):
    limite = _limite(request)
    return render(request, "assistant_ia/chat.html", {
        "limite": limite,
        "restantes": max(limite - _utilises(request), 0),
    })


@require_POST
def poser(request):
    try:
        question = (json.loads(request.body).get("question") or "").strip()
    except ValueError:
        return JsonResponse({"erreur": "Requête invalide."}, status=400)

    if not question:
        return JsonResponse({"erreur": "Écrivez une question."}, status=400)
    if len(question) > 500:
        return JsonResponse({"erreur": "Question trop longue (500 caractères maximum)."}, status=400)
    if not ia_configuree():
        return JsonResponse({"erreur": "L'assistant n'est pas encore configuré."}, status=503)

    limite = _limite(request)
    utilises = _utilises(request)
    if utilises >= limite:
        message = "Limite de questions atteinte pour aujourd'hui."
        if not request.user.is_authenticated:
            message += " Connectez-vous pour en poser davantage."
        return JsonResponse({"erreur": message}, status=429)

    passages = Passage.objects.select_related("document")
    if not request.user.is_authenticated:
        passages = passages.filter(document__public=True)
    trouves = chercher(question, passages)

    try:
        resultat = poser_question(question, trouves)
    except Exception as e:
        logger.exception("Erreur lors de l'appel à l'IA")
        message = "L'assistant est momentanément indisponible. Réessayez plus tard."
        if settings.DEBUG:
            message += f" [Détail : {type(e).__name__} : {e}]"
        return JsonResponse({"erreur": message}, status=502)

    request.session["ia_n"] = utilises + 1
    Echange.objects.create(
        utilisateur=request.user if request.user.is_authenticated else None,
        question=question,
        reponse=resultat["reponse"],
        source=resultat["source"],
    )
    resultat["restant"] = limite - utilises - 1
    return JsonResponse(resultat)