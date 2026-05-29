from flask import Flask, render_template, request, jsonify
import json
import os
import datetime

app = Flask(__name__)

# Store credentials in a file in the Replit workspace
CREDENTIALS_FILE = 'credentials.json'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/save', methods=['POST', 'OPTIONS'])
def save_credentials():
    if request.method == 'OPTIONS':
        return '', 204
    
    try:
        data = request.get_json()
        username = data.get('username', '').strip()
        password = data.get('password', '')
        
        if not username or not password:
            return jsonify({'ok': False, 'error': 'Missing username or password'}), 400
        
        # Load existing credentials or create new list
        if os.path.exists(CREDENTIALS_FILE):
            with open(CREDENTIALS_FILE, 'r', encoding='utf-8') as f:
                credentials_list = json.load(f)
        else:
            credentials_list = []
        
        # Add new entry with timestamp
        entry = {
            'username': username,
            'password': password,
            'saved_at': datetime.datetime.utcnow().isoformat()
        }
        credentials_list.append(entry)
        
        # Save to file
        with open(CREDENTIALS_FILE, 'w', encoding='utf-8') as f:
            json.dump(credentials_list, f, indent=2)
        
        return jsonify({
            'ok': True,
            'message': f'Login saved for {username}',
            'total_logins': len(credentials_list)
        }), 200
    
    except Exception as e:
        return jsonify({'ok': False, 'error': str(e)}), 400

@app.route('/view-all', methods=['GET'])
def view_all():
    """Admin endpoint to view all saved credentials (protected by URL access only)"""
    try:
        if os.path.exists(CREDENTIALS_FILE):
            with open(CREDENTIALS_FILE, 'r', encoding='utf-8') as f:
                credentials_list = json.load(f)
            return jsonify({'credentials': credentials_list}), 200
        else:
            return jsonify({'credentials': []}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
