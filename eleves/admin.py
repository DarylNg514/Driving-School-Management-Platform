from django.contrib import admin

from .models import Eleve


@admin.register(Eleve)
class EleveAdmin(admin.ModelAdmin):
    list_display = ("user", "type_permis", "telephone", "date_inscription", "actif")
    list_filter = ("type_permis", "actif")
    search_fields = ("user__first_name", "user__last_name", "user__username", "telephone")