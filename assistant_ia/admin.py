from django.contrib import admin

from .models import Echange


@admin.register(Echange)
class EchangeAdmin(admin.ModelAdmin):
    list_display = ("question", "source", "utilisateur", "date")
    list_filter = ("source", "date")
    search_fields = ("question", "reponse")
    readonly_fields = ("utilisateur", "question", "reponse", "source", "date")