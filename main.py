import speech_recognition as sr
import webbrowser
import pyttsx3 # text to speech
import pywhatkit   # for playing songs on YouTube
import pyautogui # For close the tab

recognizer = sr.Recognizer() # class jo ki speech functionality lene mai help krti hai 
engine = pyttsx3.init()

voice = engine.getProperty('voices') # taking voice here
engine.setProperty('voice', voice[1].id)  # change index if needed

def speak(text):
    print("Lisa:", text)
    engine.say(text)
    engine.runAndWait()

# command processing     
def processCommand(command):
    command = command.lower()
   
    

# play music
    if "play" in command:

        song = command.replace("play", "").strip()

        if song:
            speak(f"Playing {song}")
            pywhatkit.playonyt(song)

        else:
            speak("Please say a song name")

    
    sites = {
    "google": "https://google.com",
    "youtube": "https://www.youtube.com/",
    "linkedin": "https://linkedin.com",
    "git hub": "https://github.com",
    "chat gpt": "https://chatgpt.com/"
}

    for site in sites:

     if site in command:
        speak(f"Opening {site}")
        webbrowser.open(sites[site])
        return



# recognizer object
if __name__ == "__main__":
    recognizer = sr.Recognizer()
    speak(" initializing Lisa .....")
  

    
while True:
           

    try:

        # microphone input
        with sr.Microphone() as source:

            print("Listening...")

            recognizer.adjust_for_ambient_noise(source, duration=1)

            audio = recognizer.listen(source,timeout=5, phrase_time_limit=5)
                
            print("Recognizing...")

        # speech to text
        command = recognizer.recognize_google(audio)

        print("You said:", command)

        # stop assistant
        if "stop" in command.lower() or "exit" in command.lower():

            speak("Shutting down Lisa")

            break

        # process command
        processCommand(command)
        
        # That will close current browser tab using (:
        if "close tab" in command:
         pyautogui.hotkey("ctrl", "w")

    except sr.UnknownValueError:

        print("Could not understand audio")

    except sr.RequestError as e:

        print("Google Error:", e)

    except Exception as e:

        print("Error:", e)

        
     
          




 









 


