
from flask import jsonify, request
from app import app, db
from app.models import Menu


@app.route('/')
def home():
    return jsonify({"status": "ok"})


@app.route('/menu', methods=['GET', 'POST'])
def menu():
    if request.method == 'POST':
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "Invalid JSON data."}), 400

        name = data.get('name')

        if not isinstance(name, str) or not name.strip():
            return jsonify({"error": "Menu item name is required."}), 400

        item = Menu(name=name.strip())
        db.session.add(item)
        db.session.commit()

        return jsonify({
            "message": "Menu item created successfully.",
            "name": item.name
        }), 201

    today = Menu.query.first()

    if today:
        return jsonify({"today_special": today.name}), 200

    return jsonify({
        "error": "Sorry, the service is not available today."
    }), 404
