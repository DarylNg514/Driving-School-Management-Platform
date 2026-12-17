class PasDeCacheStatique:
    """Force le navigateur à revérifier les fichiers /static/ (utile en développement)."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if request.path.startswith("/static/"):
            response["Cache-Control"] = "no-cache"
        return response