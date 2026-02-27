import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 170)

engine.say("Hello Sayali, voice system is working.")
engine.runAndWait()