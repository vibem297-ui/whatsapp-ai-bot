from flask import Flask, request
import requests
import openai

app = Flask(__name__)

# --- API KEYS ---
OPENAI_API_KEY = "your_openai_key"
WHATSAPP_API_URL = "https://api.gupshup.io/sm/api/v1/msg"
WHATSAPP_API_KEY = "your_whatsapp_key"

# --- AI REPLY FUNCTION ---
def get_ai_reply(user_msg):
    prompt = f"Reply in friendly Hinglish: {user_msg}"
    
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=150
    )
    
    bot_reply = response["choices"][0]["message"]["content"]
    return bot_reply

# --- SEND MSG TO WHATSAPP ---
def send_whatsapp_message(to, msg):
    data = {
        "channel": "whatsapp",
        "source": "your_whatsapp_number",
        "destination": to,
        "message": msg
    }
    headers = {
        "Content-Type": "application/json",
        "apikey": WHATSAPP_API_KEY
    }
    
    requests.post(WHATSAPP_API_URL, json=data, headers=headers)

# --- MAIN WEBHOOK (Like input() in calculator) ---
@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    
    user_number = data["sender"]["phone"]
    user_message = data["message"]["text"]
    
    print("User:", user_message)
    
    ai_reply = get_ai_reply(user_message)
    
    send_whatsapp_message(user_number, ai_reply)
    
    return "ok", 200

# --- RUN SERVER ---
if __name__ == "__main__":
    app.run(port=5000)

