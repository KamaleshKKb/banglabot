from flask import Flask, request, jsonify, render_template
import requests
from config import PAGE_ACCESS_TOKEN, VERIFY_TOKEN
from ai_agent import get_bangla_reply

app = Flask(__name__)

FB_API_URL = "https://graph.facebook.com/v20.0/me/messages"

SHOP_INFO = """
আমাদের দোকানে শার্টের দাম ৫০০ টাকা।
কুরিয়ার চার্জ ৬০ টাকা (ঢাকার ভিতরে), ১২০ টাকা (ঢাকার বাইরে)।
ক্যাশ অন ডেলিভারি সুবিধা আছে।
ডেলিভারি সময় ২-৩ কার্যদিবস।
"""

@app.route("/", methods=["GET"])
def home():
    return render_template("landing.html")

@app.route("/privacy", methods=["GET"])
def privacy():
    return render_template("privacy.html")

@app.route("/terms", methods=["GET"])
def terms():
    return render_template("terms.html")

@app.route("/health", methods=["GET"])
def health():
    return "OK", 200

@app.route("/webhook", methods=["GET"])
def verify_webhook():
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")
    if mode == "subscribe" and token == VERIFY_TOKEN:
        return challenge, 200
    return "Verification failed", 403

@app.route("/webhook", methods=["POST"])
def handle_webhook():
    data = request.get_json()
    if data.get("object") != "page":
        return jsonify({"status": "ignored"}), 200
    for entry in data.get("entry", []):
        for event in entry.get("messaging", []):
            sender_id = event.get("sender", {}).get("id")
            if not sender_id:
                continue
            if event.get("message") and event["message"].get("text"):
                reply_text = get_bangla_reply(event["message"]["text"], SHOP_INFO)
                send_message(sender_id, reply_text)
    return jsonify({"status": "ok"}), 200

def send_message(recipient_id, message_text):
    params = {"access_token": PAGE_ACCESS_TOKEN}
    headers = {"Content-Type": "application/json"}
    payload = {"recipient": {"id": recipient_id}, "message": {"text": message_text}}
    try:
        r = requests.post(FB_API_URL, params=params, headers=headers, json=payload, timeout=10)
        r.raise_for_status()
    except requests.RequestException as e:
        print(f"Send message error: {e}")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
