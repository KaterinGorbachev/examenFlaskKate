from flask import Flask, Blueprint, session, render_template, url_for, request, redirect, flash, jsonify
import os
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash
import requests
from router.token import write_token, decode_token

auth = Blueprint('auth', __name__)



def connect_db(): 
    cnx = mysql.connector.connect(user=os.getenv('MYSQL_USER'), password=os.getenv('MYSQL_PASSWORD'),
                              host='localhost',
                              database='kate_exam_users')
    return cnx


@auth.before_request
def check_user_session(): 
    user_normal = session.get('user_normal')

    if user_normal: 
        if request.endpoint in ['auth.register', 'auth.login']: 
            return redirect(url_for('auth.dashboard'))
                
    else:

        token_admin = session.get('admin')

        if request.endpoint == 'auth.auth_admin': 
            if decode_token(token_admin): 
                return redirect(url_for('auth.auth_admin'))
            else: 
                session.clear()
                return redirect(url_for('home'))

        if request.endpoint == 'auth.dashboard': 
            return redirect(url_for('auth.login'))
        
    
        
    return None

            


@auth.route('/register', methods=['POST', 'GET'])
def register(): 
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        if not email or not password: 
            flash('Todos campos', 'error')
            return redirect(url_for('auth.register'))
        
        try:
            print(email, password)
            conn = connect_db()
            my_cursor = conn.cursor(dictionary=True)
            query = ("SELECT * FROM users WHERE email=%s")
            my_cursor.execute(query, (email,))

            existing = my_cursor.fetchone()
            if existing: 
                flash('Ya registrado', 'error')
                return redirect(url_for('auth.login'))
            
            password_hash = generate_password_hash(password)
            role = 'normal'    
            query = ("INSERT INTO users (email, password_hash, role) VALUES (%s, %s, %s)")
            my_cursor.execute(query, (email,password_hash,role))
            conn.commit() 

            
            query = ("SELECT * FROM users WHERE email=%s")
            my_cursor.execute(query, (email,))
            new_user = my_cursor.fetchone()

            for i in range(5): 
                data = requests.get('https://futuramaapi.com/api/random/character').json()
                favorite_name = data['name']  
                favorite_image = data['image']    
                query = ("INSERT INTO favorites (name, image, user_id) VALUES (%s, %s, %s)") 
                my_cursor.execute(query, (favorite_name,favorite_image,new_user['id']))
                conn.commit() 

            print(new_user)
            session['user_normal'] = new_user['id']     

            conn.close()

            return redirect(url_for('auth.dashboard'))

        except Exception as e: 
            #flash(f'{e}', 'error')
            print(f'{e}')
            return redirect(url_for('home'))


    else: 
        return render_template('register.html')


@auth.route('/login', methods=['POST', 'GET'])
def login(): 
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        if not email or not password: 
            flash('Todos campos', 'error')
            return redirect(url_for('auth.login'))
        
        try:
            print(email, password)
            conn = connect_db()
            my_cursor = conn.cursor(dictionary=True)
            query = ("SELECT * FROM users WHERE email=%s")
            my_cursor.execute(query, (email,))

            existing = my_cursor.fetchone()
            if existing: 
                if check_password_hash(existing['password_hash'], password): 

                    if existing['role'] != 'admin': 
                        session['user_normal'] = existing['id']    

                        conn.close()
                        return redirect(url_for('auth.dashboard'))
                    
                    else: 
                        token = write_token({'admin': 'admin'})                        
                        session['admin'] = token 
                        conn.close()
                        return render_template('home.html', admin = True)
                else: 
                    flash('wrong password', 'error')
                    return redirect(url_for('auth.login'))
            
            else: 
                flash('no registrado', 'error')
                return redirect(url_for('auth.register'))

        except Exception as e: 
            #flash(f'{e}', 'error')
            print(f'{e}')
            return redirect(url_for('home'))


    return render_template('login.html')






@auth.route('/dashboard', methods=['GET'])
def dashboard(): 

    try: 
        conn = connect_db()
        my_cursor = conn.cursor(dictionary=True)
        query = ("SELECT * FROM favorites WHERE user_id=%s")
        id = session.get('user_normal')
        my_cursor.execute(query, (id,))
        data = my_cursor.fetchall()
        conn.close()
        return render_template('dashboard.html', data = data)
    
    except Exception as e: 
        #flash(f'{e}', 'error')
        print(f'{e}')
        return redirect(url_for('home'))
    

@auth.route('/logout')
def logout(): 
    session.clear()
    return render_template('home.html')

@auth.route('/api/admin', methods=['POST', 'GET'])
def auth_admin(): 

    return render_template('admin.html')
