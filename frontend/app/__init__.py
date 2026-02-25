from flask import Flask
from config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager

import subprocess, os, atexit, signal

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev'
app.config.from_object(Config)
db = SQLAlchemy(app)
migrate = Migrate(app, db)
login = LoginManager(app)

from app import routes, models

#def start_streamlit():
## Funzione per avviare Streamlit
#    # Comando per avviare Streamlit sulla porta 8501 e senza CORS
#    cmd = ["streamlit", "run", r"lib\ai_webpage\app_streamlit.py", "--server.port=8501", "--server.enableCORS=false"]
#    # subprocess.Popen mantiene Streamlit attivo in background
#    process = subprocess.Popen(cmd)
#    return process
#
## Avvia Streamlit all'avvio di Flask
#streamlit_process = start_streamlit()

# Assicura che Streamlit venga chiuso quando Flask si chiude
#def cleanup():
#    print("Chiusura Streamlit...")
#    os.kill(streamlit_process.pid, signal.SIGTERM)

#atexit.register(cleanup)
