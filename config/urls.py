from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path
from django.views.generic import TemplateView
from assistant_ia import views as ia
from documents import views as docs
from eleves import views as el
from site_public import views as pub


def page(nom):
    return TemplateView.as_view(template_name=f"site_public/{nom}.html")


urlpatterns = [
    path("admin/", admin.site.urls),

    # Pages vitrine
    path("", pub.accueil, name="accueil"),
    path("cours/", pub.cours, name="cours"),
    path("a-propos/", page("a_propos"), name="a_propos"),
    path("equipe/", page("equipe"), name="equipe"),
    path("temoignages/", page("temoignages"), name="temoignages"),
    path("rendez-vous/", page("rendez_vous"), name="rendez_vous"),
    path("contact/", page("contact"), name="contact"),
    # ia
    path("assistant/", ia.page, name="assistant"),
    path("assistant/poser/", ia.poser, name="assistant_poser"),
    # Connexion
    path("connexion/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("deconnexion/", auth_views.LogoutView.as_view(), name="logout"),

    # Espace élève et documents
    path("mon-espace/", el.espace_eleve, name="espace_eleve"),
    path("documents/", docs.documents_publics, name="documents_publics"),
    path("mon-espace/documents/", docs.documents_eleve, name="documents_eleve"),
    path("documents/<int:pk>/fichier/", docs.telecharger, name="telecharger"),
]