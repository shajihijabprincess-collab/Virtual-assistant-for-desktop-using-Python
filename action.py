from text_to_speech import text_to_speech
from file_handling import create_file, read_file, write_file, open_file, delete_file, append_file, image_doc
from spellchecker import SpellChecker
import requests
import text_to_speech
import webbrowser
import command_matcher
import spell_correction
from Speech_to_text import command_handler

spell = SpellChecker()

import text_to_speech  # your existing module

def speak_and_display(text):
    text_to_speech.text_to_speech(text)  # speak as usual
    print("Assistant:", text)             # display text in console or GUI

def text_to_speech_display(text):
    text_to_speech.text_to_speech(text)
    print("Assistant:", text)

def correct_text(text):
    words = text.split()
    corrected_words = [spell.correction(word) if word not in spell else word for word in words]
    corrected_text = " ".join(corrected_words)
    return corrected_text

def process_user_query(raw_input, display_fn):
    corrected_input = correct_text(raw_input.lower().strip())
    response = Action(corrected_input)
    if response == "I am not able to understand":
        display_fn(("Sorry, I did not understand that. Could you please rephrase?"))
        return "Sorry, I did not understand that. Could you please rephrase?"
    return response

def get_joke():
    url = "https://official-joke-api.appspot.com/random_joke"
    try:
        response = requests.get(url)
        joke_json = response.json()
        if "setup" in joke_json and "punchline" in joke_json:
            return f"{joke_json['setup']} ... {joke_json['punchline']}"
        else:
            return "Sorry, I couldn't find a joke right now."
    except Exception:
        return "Sorry, I couldn't fetch a joke at the moment."

def handle_search_command(user_data, text_to_speech):
    if "search for" in user_data:
        search_term = user_data.split("search for")[-1].strip()
        if search_term:
            url = "https://www.google.com/search?q=" + search_term.replace(" ", "+")
            webbrowser.open(url)
            text_to_speech.text_to_speech(f"Searching Google for {search_term}")
           # text_to_speech_display(f"Searching Google for {search_term}")
            return f"Searching Google for {search_term}"
        else:
            text_to_speech.text_to_speech("Please say what you want me to search.")
           # text_to_speech_display("Please say what you want me to search.")
            return "Please say what you want me to search."
    return None  # Return None if not a search command
   
def process_user_input(user_data):
    search_response = handle_search_command(user_data)
    if search_response:
        return search_response

    handled = command_handler(user_data)
    if handled:
        return "Command executed."
    corrected_text = spell_correction.correct_text(user_data)
    matched_command = command_matcher.match_command(corrected_text)
    if matched_command:
        response = Action(matched_command)
    else:
        response = Action(corrected_text)
    return response

def Action(data):
    user_data = data.lower().strip()

    Action.awaiting_filename_for_write = False
    Action.awaiting_filename_for_create = False
    Action.awaiting_filename_for_open = False
    Action.awaiting_filename_for_delete = False
    Action.awaiting_filename_for_read = False

    if data is None:
        #text_to_speech.text_to_speech("Sorry, I did not catch that. Please try again.")
        text_to_speech_display("Sorry, I did not catch that. Please try again.")
        return "Sorry, I did not catch that. Please try again."
    user_data = data.lower().strip()  # Normalize input

    if not user_data:
       # text_to_speech.text_to_speech("Sorry, input was empty. Please try again.")
        text_to_speech_display("Sorry, input was empty. Please try again.")
        return "Sorry, input was empty. Please try again."
    
    if "jokes" in user_data or "make me laugh" in user_data or "joke" in user_data:
     joke = get_joke()    
     #text_to_speech.text_to_speech(joke)
     text_to_speech_display(joke)
     return joke

    if "name" in user_data:
        #text_to_speech.text_to_speech("My name is Virtual Assistant")   # speak as usual
        text_to_speech_display("My name is Virtual Assistant")       # display text in console or GUI
        return "My name is Virtual Assistant"
    
    if "resume" in user_data:
        import os
        file_path = r"C:\Users\moham\Downloads\ShamreenS_resume.docx"
        try:
            os.startfile(file_path)
            #text_to_speech.text_to_speech("sure mam, Opening your resume.")
            text_to_speech_display("sure mam, Opening your resume.")
            return "sure mam, Opening your resume."
        except Exception as e:
           # text_to_speech.text_to_speech(f"Could not open your resume: {str(e)}")
            text_to_speech_display(f"Could not open your resume: {str(e)}")
            return f"Could not open your resume: {str(e)}"
        
    if "id proof" in user_data or "open my id proof"in user_data:
       import os
       file_path = r"C:\Users\moham\Downloads\Aadhar Card.scan.pdf"
       try:
           os.startfile(file_path)
           #text_to_speech.text_to_speech("Sure mam, opening your Aadhaar card.")
           text_to_speech_display("Sure mam, opening your Aadhaar card.")
           return "Sure mam, opening your Aadhaar card."
       except Exception as e:
           #text_to_speech.text_to_speech(f"Could not open your Aadhaar card: {str(e)}")
           text_to_speech_display(f"Could not open your Aadhaar card: {str(e)}")
           return f"Could not open your Aadhaar card: {str(e)}"

    if "student id card" in user_data:
        import os
        file_path = r"C:\\Users\\moham\\Downloads\\studentIdCard (1).pdf"
        try:
            os.startfile(file_path)
            #text_to_speech.text_to_speech("Sure mam, opening your student ID card.")
            text_to_speech_display("Sure mam, opening your student ID card.")
            return "Sure mam, opening your student ID card."
        except Exception as e:
            #text_to_speech.text_to_speech(f"Could not open your student ID card: {str(e)}")
            text_to_speech_display(f"Could not open your student ID card: {str(e)}")
            return f"Could not open your student ID card: {str(e)}"

    elif "hello can u hear me" in user_data or "hello" in user_data: 
        #text_to_speech.text_to_speech("Hi! Yes mam, what would you like me to do for you?")
        text_to_speech_display("Hi! Yes mam, what would you like me to do for you")
        return "Hi! Yes mam, what would you like me to do for you?"

    elif "good morning" in user_data:
        #text_to_speech.text_to_speech("Good morning mam")
        text_to_speech_display("Good morning mam")
        return "Good morning mam"

    elif "thank you" in user_data or "thanks" in user_data:
        import os
        #text_to_speech.text_to_speech("it was my pleasure, mam")  # speak as usual  
        text_to_speech_display("it was my pleasure, mam")          # display text in console or GUI
        return "it was my pleasure, mam"

    elif "google" in user_data:
        import webbrowser
        webbrowser.open("https://www.google.com")
       # text_to_speech.text_to_speech("Sure mam, google.com is ready for you")
        text_to_speech_display("Sure mam, google.com is ready for you")
        return "Sure mam, google.com is ready for you"
    
    elif "youtube" in user_data:
        import webbrowser
        webbrowser.open("https://www.youtube.com/")
        #text_to_speech.text_to_speech("Sure mam, YouTube.com is ready for you")
        text_to_speech_display("Sure mam, YouTube.com is ready for you")
        return "Sure mam, YouTube.com is ready for you"

    elif "student portal" in user_data:
        import webbrowser
        url = "https://sp.srmist.edu.in/srmiststudentportal/students/template/HRDSystem.jsp#!"
        webbrowser.open(url)
        #text_to_speech.text_to_speech("Sure mam, Opening the student portal for you")
        text_to_speech_display("Sure mam, Opening the student portal for you")
        return "Sure mam, Opening the student portal for you"

    elif "calculator" in user_data:
        import os
        os.system("calc")  # Windows calculator
        #text_to_speech.text_to_speech("Ok mam, Opening calculator")
        text_to_speech_display("Ok mam, Opening calculator")
        return "Ok mam, Opening calculator"
    
    elif "notepad" in user_data:
        import os
        os.system("notepad")
        #text_to_speech.text_to_speech("Ok mam, Opening Notepad")
        text_to_speech_display("Ok mam, Opening Notepad")
        return "Ok mam, Opening Notepad"

    elif "weather" in user_data:
        import weather
        ans = weather.weather()
       # text_to_speech.text_to_speech(ans)
        text_to_speech_display(ans)
        return ans
        
    if "time now" in user_data:
        import datetime
        now = datetime.datetime.now()
        current_time = now.strftime("%H:%M")
        #text_to_speech.text_to_speech(f"The time is {current_time}")
        text_to_speech_display(f"The time is {current_time}")
        return f"The time is {current_time}"

    elif "today's date" in user_data:
        import datetime
        today = datetime.date.today()
        #text_to_speech.text_to_speech(f"Today's date is {today}")
        text_to_speech_display(f"Today's date is {today}")
        return f"Today's date is {today}"
    
    elif "latest news" in user_data or "updated news" in user_data:
        import webbrowser
        webbrowser.open("https://news.google.com")
        #text_to_speech.text_to_speech("Here are the latest news headlines.")
        text_to_speech_display("Here are the latest news headlines.")
        return "Here are the latest news headlines."
    
    elif "open mailbox" in user_data or "mailbox" in user_data:
        import webbrowser
        webbrowser.open("https://mail.google.com")
        #text_to_speech.text_to_speech("Opening your email inbox.")
        text_to_speech_display("Opening your email inbox.")
        return "Opening your email inbox."

    elif "music" in user_data:
       import webbrowser
       webbrowser.open("https://open.spotify.com/")
      # text_to_speech.text_to_speech("Playing your favorite music now.")
       text_to_speech_display("Playing your favorite music now.")
       return "Playing your favorite music now."
    
    if "song" in user_data.lower():
        import webbrowser
        parts = user_data.lower().split("song", 1)
        song_name = parts[1].strip() if len(parts) > 1 else ""

        if song_name:
           search_url = f"https://www.youtube.com/results?search_query={song_name.replace(' ', '+')}"
           webbrowser.open(search_url)
           #text_to_speech.text_to_speech(f"Playing {song_name} on YouTube.")
           text_to_speech_display(f"Playing {song_name} on YouTube.")
           return f"Playing {song_name} now."
        else:
           user_lower = user_data.lower()

        if "tamil" in user_lower:
            search_url = "https://www.youtube.com/results?search_query=Tamil+songs"
        elif "hindi" in user_lower:
            search_url = "https://www.youtube.com/results?search_query=Hindi+songs"
        elif "melody" in user_lower:
            search_url = "https://www.youtube.com/results?search_query=Melody+songs"
        elif "english" in user_lower:
            search_url = "https://www.youtube.com/results?search_query=English+songs"
        elif "latest" in user_lower:
            search_url = "https://www.youtube.com/results?search_query=Latest+songs"
        else:
            search_url = None

        if search_url:
            webbrowser.open(search_url)
            category = search_url.split('=')[1].replace('+', ' ')
           # text_to_speech.text_to_speech(f"Playing {category} on YouTube.")
            text_to_speech_display(f"Playing {category} on YouTube.")
            return f"Playing {category} now."
        else:
            #text_to_speech.text_to_speech("Sorry, I couldn't identify the song category.")
            text_to_speech_display("Sorry, I couldn't identify the song category.")
            return "Song category not recognized."

    import os
    if Action.awaiting_filename_for_write:
        parts = user_data.split(maxsplit=1)
        if len(parts) < 2:
            text_to_speech.text_to_speech("Please provide both the file name and content, mam.")
            return "Incomplete write command."
        filename, text_to_write = parts[0].strip("\"' "), parts[1]
        file_path = fr"C:\Users\moham\Desktop\VITRUAL ASSISTANT FOR DESKTOP USING PYTHON\{filename}"
        print("DEBUG: Writing to file path:", file_path)
        print("DEBUG: Writing content:", text_to_write)
        print("DEBUG: Current working directory:", os.getcwd())
        result = write_file(text_to_write, file_path)
        #text_to_speech.text_to_speech(" Successfully Completed mam.")
        text_to_speech_display(" Successfully Completed mam.")
        Action.awaiting_filename_for_write = False
        return result

    import os
    if Action.awaiting_filename_for_create:
        filename = user_data.strip("\"' ")
        file_path = fr"C:\Users\moham\Desktop\VITRUAL ASSISTANT FOR DESKTOP USING PYTHON\{filename}"
        result_create = create_file(file_path)
        os.startfile(file_path)
        #text_to_speech.text_to_speech("File successfully created, mam.")
        text_to_speech_display("File successfully created, mam.")
        Action.awaiting_filename_for_create = False
        return result_create

    import os 
    if Action.awaiting_filename_for_open:
        filename = user_data.strip("\"' ")
        file_path = fr"C:\Users\moham\Desktop\VITRUAL ASSISTANT FOR DESKTOP USING PYTHON\{filename}"
        content = open_file(file_path)
        os.startfile(file_path)
        #text_to_speech.text_to_speech(f"Opened file {filename} successfully, mam.")
        text_to_speech_display(f"Opened file {filename} successfully, mam.")
        Action.awaiting_filename_for_open = False
        return content

    import os
    if Action.awaiting_filename_for_delete:
        filename = user_data.strip("\"' ")
        file_path = fr"C:\Users\moham\Desktop\VITRUAL ASSISTANT FOR DESKTOP USING PYTHON\{filename}"
        result_delete = delete_file(file_path)
        #text_to_speech.text_to_speech(result_delete)
        text_to_speech_display(result_delete)
        Action.awaiting_filename_for_delete = False
        return result_delete

    if "create" in user_data:
        import os
        parts = user_data.split(maxsplit=1)
        if len(parts) < 2:
            text_to_speech.text_to_speech("Please specify the filename to create, mam.")
            Action.awaiting_filename_for_create = True
            return "Waiting for filename to create."
        filename = parts[1].strip("\"' ")
        file_path = fr"C:\Users\moham\Desktop\VITRUAL ASSISTANT FOR DESKTOP USING PYTHON\{filename}"
        result_create = create_file(file_path)
        os.startfile(file_path)
        #text_to_speech.text_to_speech("File successfully created, mam.")
        text_to_speech_display("File successfully created, mam.")
        return result_create
    
    if "display" in user_data:
        import os
        rest = user_data[len("display"):].strip()
        filename = rest.strip("\"' ")
        file_path = fr"C:\Users\moham\Desktop\VITRUAL ASSISTANT FOR DESKTOP USING PYTHON\{filename}"
        result = open_file(file_path)
        print("DEBUG:", result)
       # text_to_speech.text_to_speech(result)
        text_to_speech_display(result)
        return result
    
    if "read" in user_data:
       rest = user_data[len("read"):].strip()
       filename = rest.strip("\"' ")
       file_path = fr"C:\Users\moham\Desktop\VITRUAL ASSISTANT FOR DESKTOP USING PYTHON\{filename}"
       content = read_file(file_path)
      # text_to_speech.text_to_speech(content)
       text_to_speech_display(content)
       return f"Read content from {filename}."

    if "write" in user_data:
        rest = user_data[len("write"):].strip()
        parts = rest.split(maxsplit=1)  # splits into filename and content
    
        if len(parts) < 2:
           # text_to_speech.text_to_speech("Please provide both file name and content to write.")
            text_to_speech_display("Please provide both file name and content to write.")
            return "Incomplete write file command."
    
        filename = parts[0].strip("\"' ")
        text_to_write = parts[1]
        file_path = fr"C:\Users\moham\Desktop\VITRUAL ASSISTANT FOR DESKTOP USING PYTHON\{filename}"
    
        result = write_file(text_to_write, file_path)
        #text_to_speech.text_to_speech(result)
        text_to_speech_display(result)
        return result
    
    elif "append" in user_data or "A" in user_data:
      rest = user_data[len("append"):].strip()
      parts = rest.split(maxsplit=1)

      if len(parts) < 2:
       # text_to_speech.text_to_speech("Please provide both file name and content to append.")
        text_to_speech_display("Please provide both file name and content to append.")
        return "Incomplete append file command."

      filename = parts[0].strip("\"' ")
      text_to_append = parts[1]
      file_path = fr"C:\Users\moham\Desktop\VITRUAL ASSISTANT FOR DESKTOP USING PYTHON\{filename}"

      result = append_file(text_to_append, file_path)
      #text_to_speech.text_to_speech(result)
      text_to_speech_display(result)
      return result

    elif "delete" in user_data:
        import os 
        parts = user_data.split(maxsplit=2)
        if len(parts) < 2:
            text_to_speech.text_to_speech("Please specify the filename to delete, mam.")
            Action.awaiting_filename_for_delete = True
            return "Waiting for filename to delete."
        filename = parts[1].strip("\"' ")
        file_path = fr"C:\Users\moham\Desktop\VITRUAL ASSISTANT FOR DESKTOP USING PYTHON\{filename}"
        result_delete = delete_file(file_path)
        #text_to_speech.text_to_speech(result_delete)
        text_to_speech_display(result_delete)
        return result_delete
    
    if "image" in user_data:
        image_path = r"C:\Users\moham\Desktop\VITRUAL ASSISTANT FOR DESKTOP USING PYTHON\AI Assistant Image.png"
        result = image_doc(image_path)
        #text_to_speech.text_to_speech(result)         # speak as usual  
        text_to_speech_display(result)                 # display text in console or GUI
        print(result)
  
    elif "stop listening" in user_data or "exit" in user_data:
        #text_to_speech.text_to_speech("Take care, mam. Hope to catch up with you again soon")
        text_to_speech_display("Take care, mam. Hope to catch up with you again soon")
        return "Take care, mam. Hope to catch up with you again soon"

    elif "amazon" in user_data:
        import webbrowser
        webbrowser.open("http://amazon.com")
        text_to_speech_display("opening amazon app for you.")
        return "opening amazon app for you."
    
    else:
       #text_to_speech.text_to_speech("Sorry, I didn't understand that. Can you please repeat?")
       text_to_speech_display("Sorry, I didn't understand that. Can you please repeat?")
       return "Sorry, I didn't understand that. Can you please repeat?"
    