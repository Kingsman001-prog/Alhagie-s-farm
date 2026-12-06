from flask import *
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

arduino_ip = None
arduino_port = None

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/connect", methods=['POST'])
def connect():
    global arduino_ip, arduino_port
    data = request.json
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
            'status': 'Connectd',
            'message': 'Communicate with Arduino',
            'ard_data': res.json()
            
        })
    except Exception as e:
        return jsonify({
            'status':'Disconnected'
        })


@app.route("/data")
def get_data():
    if not arduino_ip:
        return jsonify({"status": "Offline", "error": "No Arduino connected yet"}), 400
    
    url = f"http://{arduino_ip}:{arduino_port}"
    try:
        res = requests.get(url, timeout=2)
        return jsonify(res.json())
        
    except Exception as e:
        return jsonify({'status': 'Offline', 'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=True)