from flask import Flask, request, jsonify, redirect, send_from_directory
from database import get_db_connection
from auth_routes import auth   
import os

app = Flask(__name__)
app.secret_key = "your_secret_key"  

app.register_blueprint(auth)

@app.route('/frontend/<path:filename>')
def serve_frontend(filename):
    """
    This allows Flask to open the frontend HTML files without creating
    a route for each individual HTML file (login, signup, verify etc.).
    """
    return send_from_directory(os.path.join(os.path.dirname(__file__), '..', 'frontend'), filename)


@app.route('/victims', methods=['POST'])
def add_victim():
    data = request.form
    name = data['name']
    location = data['location']
    contact = data['contact']
    help_type = data['help_type']

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO victims (name, location, contact, help_type) VALUES (%s, %s, %s, %s)",
        (name, location, contact, help_type)
    )
    conn.commit()
    cursor.close()
    conn.close()

    print(f"✅ New victim record added for: {name}")

    
    return redirect('/frontend/request_submit.html')


@app.route('/')
def home():
    """
    By default, open the login/signup page.
    Later, this can be changed to show a landing page or dashboard.
    """
    return redirect('/frontend/login_signup.html')


if __name__ == '__main__':
    # Flask development server
    app.run(debug=True, host='127.0.0.1', port=5000)