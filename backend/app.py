from database import get_db_connection  
from flask import Flask, request, jsonify
from flask_cors import CORS
from flask import Flask, request, jsonify
app = Flask(__name__)
from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector
import bcrypt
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

    return jsonify({"message": "Victim added successfully!"}), 201

if __name__ == '__main__':
    app.run(debug=True)
if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)

import bcrypt

# ---------------- REGISTER ---------------- #
@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')

    if not all([name, email, password]):
        return jsonify({'error': 'All fields are required!'}), 400

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Check if email already exists
    cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
    existing = cursor.fetchone()
    if existing:
        conn.close()
        return jsonify({'error': 'Email already registered!'}), 400

    # Hash password
    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    cursor.execute("INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
                   (name, email, hashed))
    conn.commit()
    conn.close()

    return jsonify({'message': 'User registered successfully!'}), 201


# ---------------- LOGIN ---------------- #
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
    user = cursor.fetchone()

    if not user:
        conn.close()
        return jsonify({'error': 'Invalid email or password!'}), 401

    if not bcrypt.checkpw(password.encode('utf-8'), user['password'].encode('utf-8')):
        conn.close()
        return jsonify({'error': 'Invalid email or password!'}), 401

    conn.close()
    return jsonify({
        'message': 'Login successful!',
        'user': {'name': user['name'], 'email': user['email']}
    }), 200
