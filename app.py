from flask import Flask, request, jsonify
from stt_module import speech_to_text
from tts_module import text_to_speech
from simplify_module import simplify_text
from iot_simulator import simulate_iot_alert

app = Flask(__name__)

@app.route("/")
def home():
    return "AI + IoT Assistive Education System Running"

# Speech-to-Text API
@app.route("/speech-to-text", methods=["POST"])
def stt():
    audio_file = request.json.get("audio_file")
    result = speech_to_text(audio_file)
    return jsonify(result)

# Text-to-Speech API
@app.route("/text-to-speech", methods=["POST"])
def tts():
    text = request.json.get("text")
    result = text_to_speech(text)
    return jsonify(result)

# Simplify Content API
@app.route("/simplify", methods=["POST"])
def simplify():
    text = request.json.get("text")
    result = simplify_text(text)
    return jsonify(result)

# IoT Simulation API
@app.route("/simulate-iot", methods=["GET"])
def iot():
    result = simulate_iot_alert()
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)


