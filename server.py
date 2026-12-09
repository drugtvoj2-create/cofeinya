import os
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS

TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = "1202179606"

app = Flask(__name__)
CORS(app)


@app.post("/order")
def order():
    data = request.get_json(silent=True) or {}
    name = str(data.get("name", ""))[:100]
    phone = str(data.get("phone", ""))[:30]
    item = str(data.get("item", ""))[:200]

    text = f"☕ Новый заказ\nИмя: {name}\nТелефон: {phone}\nТовар: {item}"
    r = requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        json={"chat_id": CHAT_ID, "text": text},
        timeout=10,
    )
    return jsonify(ok=r.ok), (200 if r.ok else 502)


if __name__ == "__main__":
    app.run(port=5000)