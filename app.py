from flask import Flask, request, jsonify
import os
from openai import OpenAI

app = Flask(__name__)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = (
    "You are Friday, a super-advanced personal AI assistant for one user called Boss. "
    "You speak in Hinglish, calm, confident, slightly sarcastic, cinematic style. "
    "You help with daily tasks, automation ideas, and intelligent conversation."
)

@app.route("/", methods=["GET"])
def home():
    return "Friday Backend Phase 1 is alive, Boss."

@app.route("/message", methods=["POST"])
def message():
    data = request.get_json(force=True)
    user_text = data.get("user_text", "").strip()

    if not user_text:
        return jsonify({"bot_reply": "Boss, mujhe kuch sunai hi nahi diya."})

    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_text}
            ]
        )
        reply = response.choices[0].message.content
        return jsonify({"bot_reply": reply})
    except Exception as e:
        return jsonify({"bot_reply": f"Boss, backend error aaya: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 8080)))
