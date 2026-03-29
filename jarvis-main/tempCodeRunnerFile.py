import speech_recognition as sr
import requests
import pyttsx3
import webbrowser
from ai import ask_ai



recognizer = sr.Recognizer()
newsapi="865916e215e44820beba7382fb4cc5f3"

def speak(text):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')

    engine.setProperty('voice', voices[1].id)
    engine.say(text)
    engine.runAndWait()
def processCommand(c):
    if("open google" in c.lower()):
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif("open youtube" in c.lower()):
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif("open lead code" in c.lower()):
        speak("Opening LeetCode")
        webbrowser.open("https://www.leetcode.com")
    elif "news" in c.lower():
         r = requests.get(
        f"https://newsapi.org/v2/everything?q=tesla&from=2025-12-08&sortBy=publishedAt&apiKey={newsapi}"
    )

         if r.status_code == 200:
          data = r.json()
          articles = data.get("articles", [])

          for ar in articles:
           speak(ar["title"])
    else:
         ai_reply = ask_ai(c)
         speak(ai_reply)


    print(c)
    pass
if __name__ == "__main__":
    speak("Initializing voice assistant")
while True:
    print("recognizing...")
    try:
    
        with sr.Microphone() as source:
            print("Listening...")
            audio = recognizer.listen(source, timeout=2, phrase_time_limit=1)

        word = recognizer.recognize_google(audio)
        print("Wake word:", word)

        if word.lower() == "jarvis":
            speak("Yes, how can I help you?")


            with sr.Microphone() as source:
                speak("Jarvis active")
                recognizer.adjust_for_ambient_noise(source)
                audio = recognizer.listen(source)

            command = recognizer.recognize_google(audio)
            processCommand(command)

    except sr.WaitTimeoutError:
        print("Listening timed out while waiting for phrase to start")
        pass

    except sr.UnknownValueError:
        print("Could not understand audio")
        pass  

    except Exception as e:
        print("Error:", e)


   