from django.shortcuts import render

from .models import Atout, Service, Tarif


def accueil(request):
    services = Service.objects.filter(actif=True)
    return render(request, "site_public/accueil.html", {
        "services": services.filter(bureau=False),
        "services_bureau": services.filter(bureau=True),
        "atouts": Atout.objects.filter(actif=True),
        "formations_une": Tarif.objects.filter(actif=True, a_la_une=True)[:3],
    })


def cours(request):
    tarifs = Tarif.objects.filter(actif=True)
    return render(request, "site_public/cours.html", {
        "formations": tarifs.filter(type=Tarif.Type.FORMATION),
        "frais": tarifs.filter(type=Tarif.Type.FRAIS),
        "fournitures": tarifs.filter(type=Tarif.Type.FOURNITURE),
    })