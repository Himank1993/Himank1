# OpenHomes NZ deployment

Build: pip install -r requirements.txt
Start: python serve.py
Health check: /healthz
Environment: SECURE_COOKIE=1

The Render entrypoint defaults to public preview mode. It blocks member registration and listing submissions so real member data is not stored on an ephemeral free instance.

For a real launch, provision persistent storage, configure DATA_DIR to that storage, and review security, moderation, email verification, password recovery, backup and privacy policies before enabling PUBLIC_REGISTRATION=1. Keep secrets and member records out of Git. No live or paid hosting is authorised by this file.
