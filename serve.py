"""Serve Bosco locally or behind a loopback ngrok agent."""
import argparse
import os

from waitress import serve


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ngrok", action="store_true")
    args = parser.parse_args()
    if not args.ngrok:
        os.environ["NGROK_DOMAIN"] = ""

    from config.wsgi import application
    from django.conf import settings

    options = {}
    if args.ngrok:
        if not settings.NGROK_DOMAIN:
            parser.error("NGROK_DOMAIN missing in .env")
        options.update(trusted_proxy="127.0.0.1", trusted_proxy_headers={"x-forwarded-proto"})
    serve(application, host="127.0.0.1", port=8765 if args.ngrok else 8000, **options)


if __name__ == "__main__":
    main()
