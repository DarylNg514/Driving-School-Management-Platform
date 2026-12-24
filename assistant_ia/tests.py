from unittest.mock import patch

from django.test import TestCase

from accounts.models import User
from .models import Echange


class AssistantTests(TestCase):
    def ask(self, data):
        return self.client.post("/assistant/poser/", data, content_type="application/json", secure=True)

    def test_invalid_data(self):
        for data in [[], {"question": 42}, {"question": " "}, {"question": "x" * 501}]:
            self.assertEqual(self.ask(data).status_code, 400)

    @patch("assistant_ia.views.ia_configuree", return_value=True)
    @patch("assistant_ia.views.LIMITE_ELEVE", 1)
    def test_account_quota(self, configured):
        user = User.objects.create_user("eleve")
        Echange.objects.create(utilisateur=user, question="Q", reponse="R", source="aucune")
        self.client.force_login(user)
        self.assertEqual(self.ask({"question": "Bonjour"}).status_code, 429)
