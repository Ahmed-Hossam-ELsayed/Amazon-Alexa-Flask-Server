# ============================================
# PC Controller Cloud Server
# ============================================
# This is a Flask-based API server deployed on Render.
#
# Purpose:
# Acts as a bridge between Alexa (AWS Lambda) and user PCs.
#
# Architecture:
# Alexa Skill (AWS Lambda) → This Server (Render) → User PC Client
#
# How it works:
# - Alexa sends commands to /command with:
#     { "user": "<user_id>", "command": "<cmd>" }
#
# - Each PC client polls /get with:
#     ?user=<user_id>
#
# - Server stores and forwards commands per user
#
# Deployment:
# Hosted on Render (https://render.com)
#
# Notes:
# - No ngrok is used
# - Supports multiple users/devices
# - Simple polling-based communication
# ============================================
from flask import Flask, request, jsonify

app = Flask(__name__)

# store commands per user
commands = {}

@app.route('/')
def home():
    return "Server is running"

@app.route('/command', methods=['POST'])
def command():
    data = request.get_json()

    user = data.get("user")
    cmd = data.get("command", "").lower()

    if not user:
        return {"error": "no user"}, 400

    commands[user] = cmd
    print(f"Received from {user}: {cmd}")

    return {"status": "ok"}

@app.route('/get', methods=['GET'])
def get_command():
    user = request.args.get("user")

    cmd = commands.get(user)
    commands[user] = None

    return {"command": cmd}
