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


        #Creare una cartella
        folder = obj_par.FolderPar("com-1")
        db["entries"] = {folder.name : folder.structure}

        
        #Creare una obj dentro alla cartella
        a = obj_par.IgnitionPar("ignition-1", "abcd1234")
        db["entries"][folder.name][a.obj_name] = a.to_json()

        b = obj_par.PostgresPar("postgres-1", 
                                ip_address="10.10.10.10", 
                                username="pippo", 
                                password="pluto", 
                                port=1234, 
                                db_name="MiddlewareDB")
    
        db["entries"][folder.name][b.obj_name] = b.to_json()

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


