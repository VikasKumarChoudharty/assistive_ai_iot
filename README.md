# AI and IoT Enabled Assistive Education System

## 📌 Project Overview

This project presents a working simulation of an **AI and IoT Enabled Assistive Technology System** designed to support instructors teaching learners with visual and hearing impairments.

The system demonstrates how Artificial Intelligence (AI) and Internet of Things (IoT) concepts can be used to:

- Convert speech to text (for hearing-impaired learners)
- Convert text to speech (for visually-impaired learners)
- Simplify instructional content
- Simulate IoT-based classroom alerts
- Provide backend API-based demonstration

This implementation is lightweight, modular, and designed for academic demonstration purposes.

---

## 🏗 Project Structure
assistive_ai_iot/
│
├── app.py
├── stt_module.py
├── tts_module.py
├── simplify_module.py
├── iot_simulator.py
├── requirements.txt
└── README.md


---

## ⚙️ Technologies Used

- Python 3.x
- Flask (Backend API)
- SpeechRecognition (Speech-to-Text)
- pyttsx3 (Text-to-Speech)
- paho-mqtt (IoT simulation concept)
- REST APIs
- Command Line Interface

---

## 🔧 System Requirements

- Python 3.8 or higher
- pip installed
- Internet connection (for Google speech recognition API)
- PyCharm or any Python IDE (recommended)

---

## 🚀 Installation & Setup Instructions

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/assistive-ai-iot.git
cd assistive-ai-iot

Step 2: Create Virtual Environment (Recommended)
python -m venv venv
Activate it:
venv\Scripts\activate

Step 3: Install Dependencies
pip install -r requirements.txt

Running the Application

Start the Flask backend:

python app.py

You should see:
Running on http://127.0.0.1:5000

🧪 API Endpoints (How to Test)
1️⃣ Home Check

Open in browser:

http://127.0.0.1:5000

2️⃣ IoT Simulation

Open in browser:
http://127.0.0.1:5000/simulate-iot
This simulates a classroom IoT alert.

3️⃣ Simplify Text (POST Request)

Using Postman:
POST http://127.0.0.1:5000/simplify
JSON Body:

{
  "text": "This system demonstrates how AI can facilitate assistance."
}

4️⃣ Text-to-Speech (POST Request)
POST http://127.0.0.1:5000/text-to-speech

Body:

{
  "text": "Welcome to inclusive education."
}

5️⃣ Speech-to-Text (POST Request)
POST http://127.0.0.1:5000/speech-to-text

Body:

{
  "audio_file": "sample_audio.wav"
}

Functional Modules

Input Acquisition Module
Speech-to-Text Module
Text-to-Speech Module
Content Simplification Module
IoT Simulation Module
Backend API Integration Module