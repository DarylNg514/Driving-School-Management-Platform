from django.contrib import admin, messages

from assistant_ia.indexation import indexer_document

from .models import Categorie, Document


@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ("nom", "ordre")
    list_editable = ("ordre",)


@admin.action(description="Réindexer pour l'assistant IA")
def reindexer(modeladmin, request, queryset):
    for doc in queryset:
        n = indexer_document(doc)
        if n:
            messages.success(request, f"« {doc.titre} » : {n} passages indexés.")
        else:
            messages.warning(
                request,
                f"« {doc.titre} » : aucun texte extrait (PDF scanné en image ou fichier non PDF).",
            )


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ("titre", "categorie", "public", "indexe", "date_ajout")
    list_filter = ("public", "categorie", "indexe")
    search_fields = ("titre", "description")
    actions = [reindexer]