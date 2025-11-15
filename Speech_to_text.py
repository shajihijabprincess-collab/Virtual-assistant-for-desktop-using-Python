import speech_recognition as sr
import os
import pyttsx3
import wikipedia

wikipedia.set_lang("en")

def Speech_to_text(timeout=5, phrase_time_limit=5):
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Please speak now...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            text = recognizer.recognize_google(audio)
            return text.lower()
        except Exception as e:
            print(f"Error recognizing speech: {str(e)}")
            return None
        
def open_file(path):
    try:
        os.startfile(path)
    except Exception as e:
        print(f"Cannot open file: {str(e)}")

def speak_text(text):
    engine = pyttsx3.init()
    rate = engine.getProperty('rate')
    engine.setProperty('rate', rate - 70)
    engine.say(text)
    engine.runAndWait()

responses = {
    "what is your name": "I am your virtual assistant.",
    "how are you": "I am doing great, thank you!",
    "tell me a joke": "Why did the scarecrow win an award? Because he was outstanding in his field!",
    "how the machine will work": "by using an energy source to transform or transmit forces and motion",
   
}

def stop_mail_notifications():
    global stop_mail_check
    stop_mail_check = True

def command_handler(command_text):
 if command_text is None:
        return False
    # Check fixed responses
 for phrase, response in responses.items():
    if phrase in command_text:
            print("Bot:", response)
            speak_text(response)
            return True
    # Open specific files
    if "open my student id card" in command_text:
        open_file(r"C:\\Users\\moham\\Downloads\\studentIdCard (1).pdf")
        return True
    if "stop the mail" in command_text or "stop" in command_text:
        stop_mail_notifications()
   
    # Wikipedia for informational queries
 if "who is" in command_text or "abbreviation" in command_text or "write a" in command_text or "drawbacks" in command_text or "advantages" in command_text or "history" in command_text or "when" in command_text or "what is" in command_text or "tell me about" in command_text or "search" in command_text or "explain" in command_text or "how" in command_text or "why" in command_text or "define" in command_text or "uses of" in command_text:
    try:
        # Properly chain replace calls on one continuous line without line breaks in the middle
        topic = (command_text
                 .replace("who is ", "")
                 .replace("what is ", "")
                 .replace("why ","")
                 .replace("tell me about ", "")
                 .replace("how ", "")
                 .replace("search  ", "")
                 .replace("explain ", "")
                 .replace("uses of ","")
                 .replace("define ","")
                 .replace("when ","")
                 .replace("history ","")
                 .replace("advantages ","")
                 .replace("drawbacks ","")
                 .replace("write a", "")
                 .replace("abbreviation ","")
                 .strip())

        print(f"Searching Wikipedia for topic: '{topic}'")

        if not topic:
            speak_text("Please specify a topic to search for.")
            return True

        summary = wikipedia.summary(topic, sentences=2)
        print("Bot:", summary)
        speak_text(summary)
        return True

    except Exception as e:
        error_msg = "Sorry, I couldn't find information on that."
        print("Bot:", error_msg)
        speak_text(error_msg)
        return True
  
def process_and_respond():
    while True:
        command = Speech_to_text()
        if command:
            print("You said:", command)
            if not command_handler(command):
                fallback_response = "Sorry, I can't help with that command yet."
                print("Bot:", fallback_response)
                speak_text(fallback_response)
        else:
            print("No speech input detected. Please try again.")

if __name__ == "__main__":
    process_and_respond()
