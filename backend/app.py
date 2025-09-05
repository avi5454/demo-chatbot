from flask import Flask, request, Response
from flask_cors import CORS
import requests
import json

app = Flask(__name__)
CORS(app)

OLLAMA_URL = "http://localhost:11434/api/generate"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    prompt = data.get("prompt", "")

    def generate():
        with requests.post(OLLAMA_URL, json={
            "model": "llama3.2",
            "prompt": prompt
        }, stream=True) as r:
            for line in r.iter_lines():
                if line:
                    chunk = json.loads(line.decode("utf-8"))
                    if "response" in chunk:
                        yield chunk["response"]

    return Response(generate(), mimetype="text/plain")

if __name__ == "__main__":
    app.run(port=5000, debug=True)
