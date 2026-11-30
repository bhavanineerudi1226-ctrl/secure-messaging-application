import base64, hashlib, os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def _key(secret):
    if not secret:
        raise ValueError("MESSAGE_KEY must be configured")
    return hashlib.sha256(secret.encode("utf-8")).digest()

def encrypt_text(plaintext, secret):
    nonce=os.urandom(12)
    encrypted=AESGCM(_key(secret)).encrypt(nonce,plaintext.encode("utf-8"),None)
    return base64.urlsafe_b64encode(nonce+encrypted).decode("ascii")

def decrypt_text(token, secret):
    raw=base64.urlsafe_b64decode(token.encode("ascii"))
    nonce,ciphertext=raw[:12],raw[12:]
    return AESGCM(_key(secret)).decrypt(nonce,ciphertext,None).decode("utf-8")
