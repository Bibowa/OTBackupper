# Libreria base database
from backupper.database import crypt
from backupper.database.structure import NAME_DB, EMPTY_DB
from backupper.utils import keygen
import json
import os

def initialize(pwd):

    salt = os.urandom(16)
    key = keygen.derive_key(pwd, salt)

    plaintext = json.dumps(EMPTY_DB).encode('utf-8')
    nonce, ciphertext = crypt.encrypt(plaintext, key)
    with open(NAME_DB, "wb") as f:
        f.write(salt + nonce + ciphertext)
    
    #Distruggi chiave
    key = b"\x00" * len(key)

    print(f"Database creato: {NAME_DB}")

def close(pwd, db):

    salt = os.urandom(16)
    key = keygen.derive_key(pwd, salt)

    plaintext = json.dumps(db).encode('utf-8')
    nonce, ciphertext = crypt.encrypt(plaintext, key)
    with open(NAME_DB, "wb") as f:
        f.write(salt + nonce + ciphertext)
    
    #Distruggi chiave
    key = b"\x00" * len(key)

    print(f"Database creato: {NAME_DB}")


def retrieve(pwd):

    plaintext_j = {}
    with open(NAME_DB, "rb") as f:
        salt = f.read(16)
        nonce = f.read(12)
        key = keygen.derive_key(pwd, salt)
        
        plaintext = crypt.decrypt(key, nonce, f.read())
        plaintext_j = json.loads(plaintext)
        print("Plaintext")
        print(plaintext_j)
        
        key = b"\x00" * len(key)
        
    return plaintext_j

