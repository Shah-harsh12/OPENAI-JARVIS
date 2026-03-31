import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser
import os
import cv2
import ollama
import time

# ------------------- Camera Setup -------------------
face_cap = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)
video_cap = cv2.VideoCapture(0)

# ------------------- Speak Function (FIXED) -------------------
def speak(text):
    try:
        engine = pyttsx3.init()   # 🔥 fresh engine every time (fixes bug)

        voices = engine.getProperty('voices')
        if len(voices) > 1:
            engine.setProperty('voice', voices[0].id)
        else:
            engine.setProperty('voice', voices[1].id)

        engine.setProperty('rate', 170)
        engine.setProperty('volume', 1.0)

        print("Speaking:", text)
        engine.say(text)
        engine.runAndWait()

    except Exception as e:
        print("Speech Error:", e)

# ------------------- Greeting -------------------
def wishMe():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good morning")
    elif 12 <= hour < 18:
        speak("Good afternoon")
    else:
        speak("Good evening")

    speak("Hello Master Harsh. I am Jarvis. How may I help you?")

# ------------------- Voice Input -------------------
def takecommand():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.2)
        r.pause_threshold = 1
        r.energy_threshold = 500

        print("Listening...")
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language="en-IN")
        print(f"User said: {query}\n")

    except Exception as e:
        print(e)
        speak("Can you please say that again")
        return "none"

    return query

# ------------------- AI Response (OLLAMA) -------------------
def get_ai_response(prompt):
    try:
        response = ollama.chat(
            model='llama3',
            messages=[
                {'role': 'system', 'content': 'You are Jarvis. Answer in 1-2 short sentences.'},
                {'role': 'user', 'content': prompt}
            ]
        )
        return response['message']['content']

    except Exception as e:
        print("AI Error:", e)
        return "Sorry, I am offline."

# ------------------- Main Program -------------------
if __name__ == '__main__':
    wishMe()

    while True:
        query = takecommand().lower()

        if query == "none":
            continue

        elif 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            result = wikipedia.summary(query, sentences=1)
            print(result)
            speak(result)

        elif 'open youtube' in query:
            webbrowser.open("https://youtube.com")
            speak("Opening YouTube")

        elif 'open google' in query:
            webbrowser.open("https://google.com")
            speak("Opening Google")

        elif 'i want to watch anime' in query:
            webbrowser.open("https://hianime.bz/home")
            speak("Opening anime site")

        elif 'play music' in query:
            music_dir = 'D:\\movies\\music\\workout'
            songs = os.listdir(music_dir)
            if songs:
                os.startfile(os.path.join(music_dir, songs[0]))

        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            print(strTime)
            speak(f"The time is {strTime}")

        elif 'open chrome' in query:
            codePath = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'
            os.startfile(codePath)
            speak("Opening Chrome")

        elif 'search' in query:
            speak("Here are your results")
            webbrowser.open(query.replace("search", ""))

        elif 'face' in query:
            speak("Starting face detection. Press A to stop.")

            while True:
                ret, video_data = video_cap.read()
                col = cv2.cvtColor(video_data, cv2.COLOR_BGR2GRAY)

                faces = face_cap.detectMultiScale(
                    col,
                    scaleFactor=1.1,
                    minNeighbors=5,
                    minSize=(30, 30)
                )

                for (x, y, w, h) in faces:
                    cv2.rectangle(video_data, (x, y), (x+w, y+h), (0, 255, 0), 2)

                cv2.imshow("Face Detection", video_data)

                if cv2.waitKey(10) == ord("a"):
                    break

            video_cap.release()
            cv2.destroyAllWindows()

        elif any(word in query for word in ["stop", "exit", "bye", "shutdown"]):
            speak("Goodbye Master Harsh. Shutting down now.")
            print("Jarvis: Shutting down.")
            break

        else:
            response = get_ai_response(query)
            print("Jarvis:", response)

            time.sleep(0.2)   # 🔥 prevents overlap bug
            speak(response)