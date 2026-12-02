import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def _kek():
    return AESGCM(bytes.fromhex(os.environ["MASTER_KEY_HEX"]))

def encrypt_for_user(username, plaintext: bytes):
    dek = AESGCM.generate_key(256)
    n1 = os.urandom(12)
    wrapped = _kek().encrypt(n1, dek, None)
    n2 = os.urandom(12)
    ct = AESGCM(dek).encrypt(n2, plaintext, None)
    d = f"secure/users/{username}"
    os.makedirs(d, exist_ok=True)
    open(f"{d}/wrapped_dek.bin", "wb").write(n1 + wrapped)
    open(f"{d}/data.enc", "wb").write(n2 + ct)

def decrypt_for_user(username):
    d = f"secure/users/{username}"
    blob = open(f"{d}/wrapped_dek.bin", "rb").read()
    dek = _kek().decrypt(blob[:12], blob[12:], None)
    blob = open(f"{d}/data.enc", "rb").read()
    return AESGCM(dek).decrypt(blob[:12], blob[12:], None)