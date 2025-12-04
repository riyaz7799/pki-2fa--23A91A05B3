# PKI-2FA microservice (Riyaz)

Files:
- student_private.pem
- student_public.pem
- main.py
- requirements.txt
- Dockerfile

Endpoint:
POST /totp/generate  body: {"encrypted_seed":"<base64>","github_repo":"<url>"}
