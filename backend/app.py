from database import get_db_connection   
from flask import Flask, request, jsonify
from flask_cors import CORS
from flask import Flask, request, jsonify
app = Flask(__name__)

@app.route('/victims', methods=['POST'])
def add_victim():
    data = request.form   # form से data आएगा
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
