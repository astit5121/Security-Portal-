from flask import Flask, request, jsonify, send_from_directory
import hashlib
import os

app = Flask(__name__, static_folder='static', static_url_path='')
users_db = {}

def hash_fingerprint_data(fingerprint_data):
    """Simulate hashing of fingerprint features"""
    return hashlib.sha256(fingerprint_data.encode()).hexdigest()

@app.route('/')
def index():
    # Serve the frontend HTML page
    return send_from_directory('static', 'index.html')

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username', '').strip()
    fingerprint = data.get('fingerprint', '').strip()
    if not username or not fingerprint:
        return jsonify({'message': 'Username and Password are required'}), 400
    if len(fingerprint) < 8:
        return jsonify({'message': 'Password data too short'}), 400
    if username in users_db:
        return jsonify({'message': 'User already exists'}), 400
    hashed_fp = hash_fingerprint_data(fingerprint)
    users_db[username] = hashed_fp
    return jsonify({'message': 'User registered successfully'}), 200

@app.route('/authenticate', methods=['POST'])
def authenticate():
    data = request.json
    username = data.get('username', '').strip()
    fingerprint = data.get('fingerprint', '').strip()
    if not username or not fingerprint:
        return jsonify({'message': 'Username and Password are required'}), 400
    if username not in users_db:
        return jsonify({'message': 'Authentication failed'}), 401
    hashed_fp = hash_fingerprint_data(fingerprint)
    if hashed_fp == users_db[username]:
        return jsonify({'message': 'Authentication successful'}), 200
    else:
        return jsonify({'message': 'Authentication failed'}), 401

if __name__ == '__main__':
    app.run(debug=True)