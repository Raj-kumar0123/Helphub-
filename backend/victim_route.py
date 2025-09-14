from flask import Blueprint, request, jsonify
from backend.database import get_db_connection

victim_routes = Blueprint('victim_routes', __name__)

@victim_routes.route('/victims', methods=['POST'])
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
    conn.close()

    return jsonify({"message": "Victim added successfully!"})
