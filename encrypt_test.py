from cryptography.hazmat.primitives.serialization import load_pem_public_key
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes
import base64

seed = b"JBSWY3DPEHPK3PXP"  # example base32 seed

with open("student_public.pem","rb") as f:
    pub = load_pem_public_key(f.read())

cipher = pub.encrypt(
    seed,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print(base64.b64encode(cipher).decode())
