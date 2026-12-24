# Lancer Bosco sous Windows

Depuis la racine du projet, dans PowerShell, avec le venv installé.

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe manage.py collectstatic --noinput
.\venv\Scripts\python.exe manage.py test
.\venv\Scripts\python.exe serve.py
```

Ouvrir http://127.0.0.1:8000/. Relancer collectstatic après une modification du CSS, des images ou du JavaScript.

Pour publier temporairement, lancer dans deux autres terminaux

```powershell
ngrok http 127.0.0.1:8765 --inspect=false
```

Vérifier que NGROK_DOMAIN dans .env correspond au domaine affiché, sans https:// ni barre finale, puis lancer

```powershell
.\venv\Scripts\python.exe serve.py --ngrok
```

Arrêter chaque commande avec Ctrl+C. Pour les processus lancés en arrière-plan, utiliser le Gestionnaire des tâches en vérifiant la ligne de commande.

Ne pas partager .env. Sur une nouvelle installation, copier .env.example vers .env et générer une nouvelle DJANGO_SECRET_KEY. Le mode IA « aucun » utilise uniquement la recherche documentaire. Pour envoyer des courriels, renseigner un serveur SMTP compatible STARTTLS et ses identifiants.
