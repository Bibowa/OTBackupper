# Gestione principali dei blocchi di codice. Organizzazione UI, backend, thread processi ecc...
#from backupper.core.process import database_step


#def main():

    #1. Decripta database e ottieni le informazioni all'interno
    #database_step()

    #2. Serializza le informazioni sulle strutture delle classi

    #3. Impiega ciclo while true per azioni su strutture delle classi

    #4. Salva le modifiche ricodificandole nel database

from flask import Flask
from flask_cors import CORS
from backupper.routes.api_system import api_system

app = Flask(__name__)
CORS(app)

app.register_blueprint(api_system, url_prefix='/api')

if __name__ == '__main__':
    app.run(debug=True, port=8000)


