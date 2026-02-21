#Funzioni di crittografia per il database

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os



def encrypt(db_content: str, key: bytes):
    nonce = os.urandom(12)
    return nonce, AESGCM(key).encrypt(nonce, db_content, None)


def decrypt(key: bytes, nonce, db_content):
    return AESGCM(key).decrypt(nonce, db_content, None)