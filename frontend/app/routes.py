from flask import render_template, flash, redirect, url_for
from app import app
from flask_login import current_user, login_user, login_required, logout_user, login_manager
import sqlalchemy as sa
from app import db
from app.forms import LoginForm
from app.models import User



@app.route('/')
@app.route('/index')
def index():
    user = {'username': 'Miguel'}
    posts = [
        {
            'author': {'username': 'John'},
            'body': 'Beautiful day in Portland!'
        },
        {
            'author': {'username': 'Susan'},
            'body': 'The Avengers movie was so cool!'
        }
    ]
    return render_template('index.html', title='Home', user=user, post=posts) 


@app.route('/streamlit-page')
def render_streamlit():
    streamlit_url = "http://localhost:8501"
    return render_template("streamlit-page.html", streamlit_url=streamlit_url)

@app.route("/print-assistance")
@login_required
def print_assistance():

    prova = {
        'assistenza' : 'assistenza 1 su Alubel'
    }

    return render_template('print_assistance.html', prova=prova)

@app.route("/settings")
@login_required
def settings():
    return render_template('settings.html')


@app.route("/disk")
@login_required
def disk():
    return render_template('disk.html')

@app.route('/get-assistance-data', methods=['GET'])
@login_required
def get_board_data():
    return None #monday_requests.get_assistance_sw_data()


@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = LoginForm()
    if form.validate_on_submit():
        user = db.session.scalar(
            sa.select(User).where(User.username == form.username.data))
        if user is None or not user.check_password(form.password.data):
            flash('Password o username non valido')
            return redirect(url_for('login'))
        login_user(user, remember=form.remember_me.data)
        return redirect(url_for('index'))
    return render_template('login.html', title='Login', form=form)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))