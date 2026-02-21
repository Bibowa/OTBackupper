# Processi core delle varie fasi
import os
from backupper.database.structure import NAME_DB
from backupper.database import action
from getpass import getpass

from backupper.models import obj_par


### DATABASE
def database_step():
    if os.path.exists(NAME_DB):
        print("Inserisci password: ")
        pwd_1 = getpass("Password: ")

        db = action.retrieve(pwd_1)
        print(type(db))
        #db["entries"] = [1]

        a = obj_par.IgnitionPar("abcd1234")
        db["entries"] = [a.to_json()]

        action.close(pwd_1, db)

    else:
        #Chiedi chiave 
        print("Inizializzazione database - crea una master password")
        pwd_1 = getpass("Master password: ")
        pwd_2 = getpass("Conferma :")

        if pwd_1 != pwd_2:
            print("Le password non coincidono")
        else:
            action.initialize(pwd_1)


