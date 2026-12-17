from django.contrib import admin

from .models import Atout, Service, Tarif


@admin.register(Tarif)
class TarifAdmin(admin.ModelAdmin):
    list_display = ("nom", "type", "montant_affiche", "duree", "a_la_une", "ordre", "actif")
    list_editable = ("a_la_une", "ordre", "actif")
    list_filter = ("type", "actif")
    search_fields = ("nom", "description")

    @admin.display(description="Prix")
    def montant_affiche(self, obj):
        texte = obj.montant
        if obj.unite_prix and not obj.mention_prix:
            texte += f" {obj.unite_prix}"
        return texte


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("nom", "icone", "bureau", "ordre", "actif")
    list_editable = ("ordre", "actif")
    list_filter = ("bureau", "actif")
    search_fields = ("nom", "description")


@admin.register(Atout)
class AtoutAdmin(admin.ModelAdmin):
    list_display = ("texte", "icone", "ordre", "actif")
    list_editable = ("ordre", "actif")