import os
import hmac
import requests

from dotenv import load_dotenv
from nano_tools.engine import nano_tools
from flask import Flask, request, jsonify

load_dotenv()

app = Flask(__name__)

CLOUDFLARE_URL = "https://nano-ai-server.ujjwalkhandekar9.workers.dev"


@app.before_request
def verify_bridge_token():
    if request.path == "/health":
        return None

    saved_token = os.environ.get("NANO_BRIDGE_TOKEN")

    if not saved_token:
        return jsonify({"error": "Bridge security not configured"}), 503

    provided_token = request.headers.get("X-NANO-BRIDGE-TOKEN", "")

    if not hmac.compare_digest(provided_token, saved_token):
        return jsonify({"error": "Unauthorized"}), 401


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "name": "NANO AI Bridge",
        "status": "online"
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "NANO AI Bridge"
    })


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"error": "Message is required"}), 400

    nano_name = os.environ.get("NANO_NAME")
    nano_password = os.environ.get("NANO_PASSWORD")

    if not nano_name or not nano_password:
        return jsonify({"error": "Login credentials are not configured"}), 503

    try:
        response = requests.post(
            CLOUDFLARE_URL,
            json={"message": message},
            headers={
                "X-NANO-NAME": nano_name,
                "X-NANO-PASSWORD": nano_password
            },
            timeout=60
        )

        return jsonify(response.json()), response.status_code

    except requests.RequestException:
        return jsonify({"error": "Cloudflare connection failed"}), 502

    except ValueError:
        return jsonify({"error": "Invalid server response"}), 502


@app.route("/tools", methods=["GET"])
def tools_status():
    return jsonify({
        "engine": nano_tools.status(),
        "system_info": nano_tools.system_info(),
        "current_time": nano_tools.current_time()
    })


@app.route("/tools/time", methods=["GET"])
def tools_time():
    return jsonify({
        "current_time": nano_tools.current_time()
    })


@app.route("/tools/system", methods=["GET"])
def tools_system():
    return jsonify({
        "system_info": nano_tools.system_info()
    })


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
