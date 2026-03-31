# 🤖 Jarvis AI Assistant (Offline Voice Assistant)

Jarvis is a Python-based AI voice assistant that can listen, understand, and respond to user commands. It supports voice interaction, web automation, face detection, and offline AI responses using Ollama.

---

## 🚀 Features

* 🎤 Voice recognition (Speech-to-Text)
* 🔊 Text-to-Speech (Jarvis speaks back)
* 🧠 Offline AI responses using Ollama (LLaMA 3)
* 🌐 Open websites (YouTube, Google, etc.)
* 📖 Wikipedia search
* 🎵 Play music from local directory
* 🕒 Tell current time
* 📷 Face detection using OpenCV
* 🧑‍💻 Fully offline (no API cost)

---

## 🛠️ Technologies & Libraries Used

* `pyttsx3` → Text-to-Speech
* `speech_recognition` → Voice input
* `wikipedia` → Fetch information
* `webbrowser` → Open websites
* `opencv-python (cv2)` → Face detection
* `ollama` → Offline AI model
* `pyaudio` → Microphone input
* `datetime`, `os`, `time` → Built-in Python modules

---

## 📦 Installation & Setup

### 1️⃣ Clone or Download Project

```bash
git clone <your-repo-link>
cd jarvis-project
```

---

### 2️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install Required Libraries

```bash
pip install pyttsx3 SpeechRecognition wikipedia opencv-python pyaudio ollama
```

---

### 4️⃣ Install Ollama (IMPORTANT)

Download and install Ollama from:
👉 https://ollama.com

---

### 5️⃣ Download AI Model

Run this in terminal:

```bash
ollama run llama3
```

(First time it will download the model)

---

## ▶️ How to Run

```bash
python jarvis.py
```

---

## 🎤 How to Use

Once started, Jarvis will greet you and wait for commands.

### Example Commands:

* "Open YouTube"
* "Open Google"
* "Search Python programming"
* "Play music"
* "What is machine learning on Wikipedia"
* "What is the time"
* "Start face detection"
* "Stop" / "Exit"

---

## ⚠️ Important Notes

* Make sure microphone is enabled 🎤
* Ensure speakers/headphones are working 🔊
* Keep Ollama running in background
* Press **'A' key** to stop face detection window

---

## 🧪 Troubleshooting

### ❌ Jarvis not speaking

* Check system volume
* Reinstall pyttsx3:

```bash
pip uninstall pyttsx3 -y
pip install pyttsx3
```

---

### ❌ Microphone not working

* Install PyAudio properly
* Check microphone permissions

---

### ❌ AI not responding

* Ensure Ollama is running:

```bash
ollama run llama3
```

---

## 🔥 Future Improvements

* Wake word detection (“Hey Jarvis”)
* GUI (Iron Man style interface)
* Chat memory (context-aware AI)
* More automation (apps, system control)
* Better human-like voice

---

## 👨‍💻 Author

Developed by **Harsh Shah**
AI & ML Enthusiast 🚀

---

## ⭐ Support

If you like this project:

* Star ⭐ the repo
* Share with friends
* Improve and build your own AI assistant!

---
