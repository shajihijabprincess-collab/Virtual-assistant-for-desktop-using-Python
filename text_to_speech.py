import pyttsx3
import threading
import pythoncom  

def text_to_speech(text):
    def speak():
        pythoncom.CoInitialize() 
        engine = pyttsx3.init()
        rate = engine.getProperty('rate')
        engine.setProperty('rate', rate - 70)
        engine.say(text)
        engine.runAndWait()
    threading.Thread(target=speak).start()

say_text = text_to_speech 

def remind_drink_water():
    message = "Reminder: Time to drink water!"
    print(message)
    say_text(message)

def remind_walk():
    message = "Reminder: Time to take a walk!"
    print(message)
    say_text(message)

text_to_speech(" ")
