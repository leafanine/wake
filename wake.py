from flask import Flask, request, jsonify
from wakeonlan import send_magic_packet
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

@app.route("/")
def home():
    return "WoL relay running!"

@app.route("/wake")
def wake_pc():
    mac_address = os.getenv("PC_MAC_ADDR")
    
    if not mac_address:
        return jsonify({
            "status": "error", 
            "message": "PC_MAC_ADDR not found. Please set it in your .env file."
        }), 500
    
    try:
        send_magic_packet(mac_address)
        return jsonify({
            "status": "success", 
            "message": f"Magic packet sent to {mac_address}. Waking PC..."
        })
    except Exception as e:
        return jsonify({
            "status": "error", 
            "message": f"Failed to send magic packet: {str(e)}"
        }), 500

if __name__ == "__main__":
    # Use environment variable for port if available, otherwise default to 8080
    port = int(os.getenv("PORT", 8080))
    app.run(host="0.0.0.0", port=port)