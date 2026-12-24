import os
import sys
import requests

from dotenv import load_dotenv

if __name__ == "__main__":
    load_dotenv()
    cle = os.environ.get("GEMINI_API_KEY", "")
    modele = sys.argv[1] if len(sys.argv) > 1 else "gemini-flash-latest"

    r = requests.post(
        f"https://generativelanguage.googleapis.com/v1beta/models/{modele}:generateContent",
        headers={"x-goog-api-key": cle, "content-type": "application/json"},
        json={
            "systemInstruction": {"parts": [{"text": "Tu réponds en français, très brièvement."}]},
            "contents": [{"role": "user", "parts": [{"text": "Que signifie un panneau STOP ?"}]}],
        },
        timeout=60,
    )
    print("Modèle :", modele)
    print("Statut :", r.status_code)
    print(r.text[:800])