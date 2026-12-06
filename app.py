from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

# Fallback for PC testing only - Vercel will ignore this
arduino_ip = None
arduino_port = None

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/connect", methods=['POST'])
def connect():
    global arduino_ip, arduino_port
    data = request.json or {}
    Ip = data.get('ip')
    port = data.get('port')

    arduino_ip = Ip
    arduino_port = port

    url = f"http://{arduino_ip}:{arduino_port}"
    print(url)
    try:
        res = requests.get(url, timeout=3)
        print(res.json())
        return jsonify({
            'status': 'Connected',  # Fixed typo: was 'Connectd'
            'message': 'Communicate with Arduino',
            'ard_data': res.json()
        })
    except Exception as e:
        return jsonify({
            'status': 'Disconnected',
            'error': str(e)
        })

@app.route("/data")
def get_data():
    # ✅ VERCEL FIX: Get IP from URL ?ip=...&port=... first, else use global
    ip = request.args.get('ip') or arduino_ip
    port = request.args.get('port') or arduino_port

    if not ip:
        return jsonify({"status": "Offline", "error": "No Arduino connected yet"}), 400

    url = f"http://{ip}:{port}"
    try:
        res = requests.get(url, timeout=2)
        return jsonify(res.json())
    except Exception as e:
        return jsonify({'status': 'Offline', 'error': str(e)}), 500

# Vercel does NOT need app.run - but keep it for PC testing
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=True)