import os

from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import openai

try:
    from llama_cpp import Llama
except ImportError:
    Llama = None

load_dotenv()

app = Flask(__name__)
openai.api_key = os.getenv("OPENAI_API_KEY")
local_model_path = os.getenv("LOCAL_MODEL_PATH", "").strip()
llama = None

if local_model_path:
    if Llama is None:
        raise RuntimeError(
            "LOCAL_MODEL_PATH is set but llama_cpp is not installed. Install requirements or unset LOCAL_MODEL_PATH."
        )
    if not os.path.exists(local_model_path):
        raise FileNotFoundError(f"LOCAL_MODEL_PATH file not found: {local_model_path}")
    llama = Llama(model_path=local_model_path)

@app.route("/")
def index():
    return render_template("index.html")

def generate_local_answer(prompt: str) -> str:
    response = llama(prompt=prompt, max_tokens=300, temperature=0.7)
    text = response["choices"][0]["text"]
    return text.strip() if isinstance(text, str) else str(text).strip()

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json() or {}
    prompt = data.get("prompt", "").strip()
    if not prompt:
        return jsonify({"error": "Prompt is required."}), 400

    if llama is not None:
        try:
            answer = generate_local_answer(prompt)
            return jsonify({"answer": answer})
        except Exception as exc:
            return jsonify({"error": f"Local model error: {exc}"}), 500

    if not openai.api_key:
        return jsonify({"error": "OPENAI_API_KEY environment variable is not set and no local model is configured."}), 500

    try:
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "user", "content": prompt},
            ],
            max_tokens=300,
            temperature=0.7,
        )
        answer = response.choices[0].message["content"].strip()
        return jsonify({"answer": answer})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500

if __name__ == "__main__":
    app.run(debug=True)
