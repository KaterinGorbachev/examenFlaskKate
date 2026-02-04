from flask import Flask, Blueprint, session, render_template, url_for, request, redirect
import os
from router.auth import auth
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

app.secret_key = os.getenv('SECRET_KEY')

app.register_blueprint(auth)

def page_not_found(e):
  return render_template('404.html'), 404

app.register_error_handler(404, page_not_found)

@app.route('/')
def home(): 
   print(generate_password_hash('admin'))
   return render_template('home.html')

@app.route('/about')
def about(): 
   return render_template('about.html')

if __name__ == '__main__': 
    app.run(debug=True)