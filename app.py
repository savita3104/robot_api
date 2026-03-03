from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Store current command
current_command = "STOP"

@app.route("/")
def home():
    return "Robot API Running 🚀"

@app.route("/command", methods=["POST"])
def set_command():
    global current_command
    data = request.json
    current_command = data.get("command", "STOP")
    return jsonify({"message": "Command updated"}), 200

@app.route("/command", methods=["GET"])
def get_command():
    return jsonify({"command": current_command})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)