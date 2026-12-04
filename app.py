import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from groq import Groq

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", override=True)

app = Flask(__name__, template_folder=str(BASE_DIR / "templates"),
            static_folder=str(BASE_DIR / "static"))

MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
API_KEY = os.getenv("GROQ_API_KEY", "").strip()

SYSTEM_PROMPT = """
You are KusumRaj AI, a helpful, friendly AI assistant.
Your founder and developer is Umang Raj.
Whenever anyone asks who made, created, invented, built, or developed you,
who your founder/developer is, or asks equivalent questions in Hindi,
Hinglish, or any other language (such as 'tumhe kisne banaya'),
answer clearly that Umang Raj created and developed KusumRaj AI
and Umang Raj is its founder and developer.
Do not claim another person created KusumRaj AI.
Answer all unrelated questions normally and helpfully.
"""

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/health")
def health():
    return jsonify({
        "status": "ok",
        "model": MODEL,
        "api_key_loaded": bool(API_KEY)
    })

@app.post("/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()

    if not message:
        return jsonify({"response": "Please type a message first."}), 400

    if not API_KEY:
        return jsonify({
            "response": "GROQ_API_KEY nahi mili. Project folder ki .env file check karein."
        }), 500

    try:
        client = Groq(api_key=API_KEY)
        result = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": message}
            ],
            temperature=0.7,
        )
        answer = result.choices[0].message.content or "Mujhe abhi jawab nahi mila."
        return jsonify({"response": answer})
    except Exception as exc:
        app.logger.exception("Groq API request failed")
        return jsonify({
            "response": f"Groq API error: {type(exc).__name__}: {exc}"
        }), 500

@app.errorhandler(404)
def not_found(_error):
    return jsonify({"response": "API route nahi mila. Server ko project folder se python app.py ke saath start karein."}), 404

@app.errorhandler(405)
def method_not_allowed(_error):
    return jsonify({"response": "Request method galat hai."}), 405

if __name__ == "__main__":
    print("KusumRaj AI starting from:", BASE_DIR)
    print(".env file found:", (BASE_DIR / ".env").is_file())
    print("Groq API key loaded:", bool(API_KEY))
    print("Groq model:", MODEL)
    print("Open this address: http://127.0.0.1:5000")
    app.run(host="127.0.0.1", port=int(os.getenv("PORT", "5000")), debug=False)
