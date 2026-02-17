
from flask import Flask, request, jsonify

app = Flask(__name__)

users = []
user_id_counter = 1
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users)



# POST - Add new user

@app.route('/users', methods=['POST'])
def add_user():
    global user_id_counter
    
    data = request.get_json()

    # Simple validation
    if not data or 'name' not in data or 'email' not in data:
        return jsonify({"error": "Name and Email required"}), 400

    new_user = {
        "id": user_id_counter,
        "name": data["name"],
        "email": data["email"]
    }

    users.append(new_user)
    user_id_counter += 1

    return jsonify(new_user), 201


# PUT - Update user

@app.route('/users/<int:id>', methods=['PUT'])
def update_user(id):
    data = request.get_json()

    for user in users:
        if user["id"] == id:
            user["name"] = data.get("name", user["name"])
            user["email"] = data.get("email", user["email"])
            return jsonify(user)

    return jsonify({"error": "User not found"}), 404

# DELETE - Delete user

@app.route('/users/<int:id>', methods=['DELETE'])
def delete_user(id):
    for user in users:
        if user["id"] == id:
            users.remove(user)
            return jsonify({"message": "User deleted"})

    return jsonify({"error": "User not found"}), 404


# Run the app
if __name__ == '__main__':
    app.run(debug=True)
