# Processi core delle varie fasi
import os
from backupper.models.structure_db import NAME_DB
from backupper.services import database
from getpass import getpass


### DATABASE
def database_step():
    if os.path.exists(NAME_DB):
        print("Inserisci password: ")
        pwd_1 = getpass("Password: ")

        db = database.retrieve(pwd_1)
        print(type(db))
        db["entries"] = [1]

        database.close(pwd_1, db)

    else:
        #Chiedi chiave 
        print("Inizializzazione database - crea una master password")
        pwd_1 = getpass("Master password: ")
        pwd_2 = getpass("Conferma :")

        if pwd_1 != pwd_2:
            print("Le password non coincidono")
        else:
            database.initialize(pwd_1)


