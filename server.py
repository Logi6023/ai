from flask import Flask, request, jsonify
from flask_cors import CORS
from groq import Groq
import os

app = Flask(__name__)
CORS(app)

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    prompt = data.get("prompt", "")

    response = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[{"role": "user", "content": prompt}]
    )

    reply = response.choices[0].message.content  # ✅ javítva

    return jsonify({"reply": reply})

@app.route("/", methods=["GET"])
def home():
    return "LogiAI Groq backend is running!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
