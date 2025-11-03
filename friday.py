import speech_recognition as sr
from gtts import gTTS
import playsound
import os
import webbrowser
import wikipedia
import music_library
import sys
import difflib

def speak(text):
    print("Friday said:", text)
    tts = gTTS(text = text, lang = "en", slow = False)
    filename = "her_voice.mp3"
    tts.save(filename)
    playsound.playsound(filename)
    os.remove(filename)
    
recognizer = sr.Recognizer()

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration = 0.5)
        recognizer.energy_threshold = 300
        recognizer.dynamic_energy_threshold = False
        
        audio = recognizer.listen(source)
        
        try:
            command = recognizer.recognize_google(audio, language = "en-in")
            print("Boss said:", command)
            return command.lower()
        except:
            speak("Sorry, I could not understand.")
            return ""
        
def mycommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")   
        
    elif "open github" in c.lower():
        webbrowser.open("https://github.com")
        
    elif "open chatgpt" in c.lower():
        webbrowser.open("https://chatgpt.com")
        
    elif "google" in c.lower():
        speak("what can i search for you")
        topic = listen()
        webbrowser.open("https://www.google.com/search?q={topic}")
        speak("Here is what i found for your {topic}")
    
    elif "who created you" in c.lower():
        speak("I was created by my boss jay")
        
    elif c.lower().startswith("play"):
        song = c.lower().replace("play", "", 1).strip()
        
        if song in music_library.music:
            webbrowser.open(music_library.music[song])
        else:
            speak("No song found")
        
    elif "information" in c.lower() or "tell me about" in c.lower() or "who is this" in c.lower(): 
        speak("what do u want to know about")   
        topic = listen()
        
        try:
            info = wikipedia.summary(topic, sentences = 2)
            speak(info)
        except:
            speak("sorry couldn't find the result.")


if __name__ == "__main__":
    speak("Activating Friday...")
    
    while True:   
        try:    
            with sr.Microphone() as source:
                print("Listening for wake word...")
                audio = recognizer.listen(source, timeout = 5, phrase_time_limit = 5) 
            word = recognizer.recognize_google(audio)
                
            if word.lower() == "alexa":
                speak("yes boss!")
                
                while True:
                    command = listen()
                    if command != "":
                        mycommand(command)
                        
                        if "exit" in command or "quit" in command:
                            speak("Good bye boss, see you until you call me")
                            sys.exit(0)
                        
        except Exception as e:
            print("Error:", e)

            
        
        
    
