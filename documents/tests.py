from django.test import TestCase

from accounts.models import User
from .models import Document


class DocumentAccessTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("eleve")
        doc = Document.objects.create(titre="Prive", fichier="documents/test.pdf")
        self.url = f"/documents/{doc.pk}/fichier/"

    def test_guest(self):
        self.assertEqual(self.client.get(self.url, secure=True).status_code, 302)
        self.assertNotContains(self.client.get("/documents/", secure=True), "Prive")

    def test_inactive_profile(self):
        profile = self.user.profil_eleve
        profile.actif = False
        profile.save()
        self.client.force_login(self.user)
        for url in [self.url, "/mon-espace/", "/mon-espace/documents/"]:
            self.assertEqual(self.client.get(url, secure=True).status_code, 403)

    def test_active_profile(self):
        self.client.force_login(self.user)
        self.assertContains(self.client.get("/mon-espace/documents/", secure=True), "Prive")
