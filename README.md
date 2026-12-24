# Site web et espace élèves pour une auto-école

Site web pour une auto-école, avec présentation des services, des formations et des tarifs, prise de rendez-vous, un espace élèves et un assistant IA qui répond aux questions à partir des documents de l'école.

Projet développé pour une auto-école à la demande de son propriétaire.

## Fonctionnalités

**Site public (visiteurs)**

- Présentation de l'école, de ses services et de ses formations.
- Tarifs affichés et prise de rendez-vous avec calendrier.
- Assistant IA qui répond aux questions des visiteurs.

**Espace élève (sur connexion)**

- Inscription et connexion des élèves déjà inscrits.
- Consultation et téléchargement de leurs documents.
- Accès aux informations de leur dossier (examens théoriques et pratiques).
- Assistant IA pour leurs questions.

**Administration**

- Gestion des élèves, des formations, des tarifs et des documents.
- Téléversement des PDF qui alimentent l'assistant IA.
- Interface d'administration Django personnalisée.

## Fonctionnement de l'assistant IA

L'assistant répond d'abord à partir des PDF fournis par l'école.

## Technologies

- Python, Django
- PostgreSQL
- HTML, CSS, JavaScript
- gemini-3.5-flash-lite (modèle IA)
