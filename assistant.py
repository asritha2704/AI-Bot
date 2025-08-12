import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    """Speak the given text aloud."""
    engine.say(text)
    engine.runAndWait()

def listen():
    """Listen to user's voice and convert it to text."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = recognizer.listen(source)

        try:
            command = recognizer.recognize_google(audio)
            print(f"🗣️ You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that.")
            return ""
        except sr.RequestError:
            speak("Network error. Please check your connection.")
            return ""

def handle_command(command):
    """Respond to specific voice commands."""
    if "time" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {now}")
    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google for you.")
    elif "exit" in command or "stop" in command:
        speak("Goodbye, Asritha!")
        exit()
    else:
        speak("I'm still learning. Try asking something else.")

# Start the assistant
speak("Hi Asritha! I'm your desktop assistant. How can I help you today?")

while True:
    user_input = listen()
    if user_input:
        handle_command(user_input)