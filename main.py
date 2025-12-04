from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import base64
import pyotp
from cryptography.hazmat.primitives.serialization import load_pem_private_key
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes

app = FastAPI()

class SeedRequest(BaseModel):
    encrypted_seed: str
    github_repo: str = None

def load_private():
    with open("student_private.pem", "rb") as f:
        return load_pem_private_key(f.read(), password=None)

@app.post("/totp/generate")
def totp_generate(req: SeedRequest):
    try:
        private_key = load_private()
    except Exception:
        raise HTTPException(status_code=500, detail="Private key missing or invalid")

    try:
        encrypted = base64.b64decode(req.encrypted_seed)
    except Exception:
        raise HTTPException(status_code=400, detail="encrypted_seed is not valid base64")

    try:
        seed = private_key.decrypt(
            encrypted,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
    except Exception:
        raise HTTPException(status_code=400, detail="Decryption failed")

    seed_str = seed.decode(errors="ignore").strip()
    try:
        totp_code = pyotp.TOTP(seed_str).now()
    except Exception:
        import base64 as _b32
        seed_b32 = _b32.b32encode(seed).decode()
        totp_code = pyotp.TOTP(seed_b32).now()

    return {"totp": totp_code}
