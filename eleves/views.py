from django.core.exceptions import PermissionDenied
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render


@login_required
def espace_eleve(request):
    if not request.user.est_eleve:
        return redirect("admin:index")
    if not request.user.acces_documents:
        raise PermissionDenied
    return render(request, "eleves/espace.html", {"eleve": request.user.profil_eleve})