from django.core.exceptions import PermissionDenied
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import redirect_to_login
from django.http import FileResponse
from django.shortcuts import get_object_or_404, render

from .models import Document


def _tries():
    return Document.objects.select_related("categorie").order_by(
        "categorie__ordre", "categorie__nom", "titre"
    )


def documents_publics(request):
    docs = _tries().filter(public=True)
    return render(
        request, "documents/liste.html", {"documents": docs, "titre_page": "Documents"}
    )


@login_required
def documents_eleve(request):
    if not request.user.acces_documents:
        raise PermissionDenied
    return render(
        request,
        "documents/liste.html",
        {"documents": _tries(), "titre_page": "Mes documents"},
    )


def telecharger(request, pk):
    doc = get_object_or_404(Document, pk=pk)
    if not doc.public and not request.user.is_authenticated:
        return redirect_to_login(request.get_full_path())
    if not doc.public and not request.user.acces_documents:
        raise PermissionDenied
    return FileResponse(doc.fichier.open("rb"))