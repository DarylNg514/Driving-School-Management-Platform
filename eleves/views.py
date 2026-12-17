from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render


@login_required
def espace_eleve(request):
    if not request.user.est_eleve:
        return redirect("admin:index")
    return render(request, "eleves/espace.html", {"eleve": request.user.profil_eleve})