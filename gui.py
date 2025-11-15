from action import process_user_input
import PIL.Image as PilImage
from PIL import ImageTk
import speak_display_module as text_to_speech
from text_to_speech import text_to_speech
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from send_mail import send_email_gmail
from reminder_tasks import schedule_reminders
from action import handle_search_command
from Speech_to_text import Speech_to_text
from Speech_to_text import command_handler
from tkinter import*
from googletrans import Translator
from tkinter import messagebox
import Speech_to_text
import action
import text_to_speech
import spell_correction
import command_matcher
import mail_reader
import threading
import time
import requests
import comtypes
import asyncio 

root = Tk()
root.title("AI Assistant")
root.geometry("670x780")
root.resizable(False, False)
root.config(bg="#6F8FAF")
translator = Translator()
   
def on_closing():
    #print("Closing application...")
    import time
    time.sleep(0.2)  # Give threads a moment to finish
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_closing)

def main_loop():
    while True:
        user_input = input("You: ")  # Use keyboard input for testing
        if user_input:
            response = action.process_user_input(user_input)
            text_to_speech.text_to_speech(response)

def process_user_input(user_data):
    # Handle search commands first
    search_response = handle_search_command(user_data, text_to_speech)
    if search_response:
        return search_response

    # Spell correction, command matching, and executing actions
    handled = command_handler(user_data)
    if handled:
        return "Command executed."
    
    corrected_text = spell_correction.correct_text(user_data)
    matched_command = command_matcher.match_command(corrected_text)
 
    if matched_command:
        response = action.Action(matched_command) 
    else:
        response = action.Action(corrected_text)
        return response

def ask():
    user_val = Speech_to_text.Speech_to_text()
    if user_val is None:
        Text.insert(END, 'User---> Sorry, could not recognize speech.\n')
        Text.see("end")
        Text.update()
        return
    
    bot_val = process_user_input(user_val)
    
    #Text.insert(END, 'User--->' + user_val + '\n')
    Text.see("end")
    Text.update()
    
    if bot_val is not None:
        #text_to_speech_display(bot_val)
        if bot_val == "ok mam":
            print("Exit command received, closing app.")
            root.destroy()

def del_text():
   Text.delete('1.0', "end")
    
def stop():
  root.destroy()

def send():
   send= Entry.get()
   #bot = action.Action(send)
   bot = process_user_input(send)
   Text.insert(END,"User--->"+send+"\n")
   if bot != None:
       Text.insert(END,"BOT<---"+str(bot)+"\n")
   if bot=="ok mam":
       root.destroy()

import asyncio
async def translate_async(text):
    translated_obj = await translator.translate(text, dest='ta')
    return translated_obj.text

def translate():
    send_text = Entry.get()
    if not send_text.strip():
        Text.insert("end", "BOT<---Please enter text to translate.\n")
        return

    try:
        # Run the async function synchronously
        translated = asyncio.run(translate_async(send_text))
        Text.insert("end", "BOT<---" + translated + "\n")
    except Exception as e:
        Text.insert("end", f"BOT<---Translation error: {str(e)}\n")

def send_mail_from_gui():
    sender =  "ss3908@srmist.edu.in"     
    password = " "      
    
    receiver = "shaji.hijabprincess@gmail.com"  
    
    subject = "for testing gmail AI"
    body = "hai mam, how are you?  i am your vitrual assistant"

    result = send_email_gmail(sender, password, receiver, subject, body)
    Text.insert(END, f"BOT<--- {result}\n")

def check_mail_and_notify():
    mail_reader.notify_new_mails()
    mail_reader.send_mail_from_gui()

stop_mail_check = False  # Global flag to control the loop

def periodic_check_and_notify(interval=60):
    def check_loop():
        while True:
            try:
                mail_reader.notify_new_mails()
            except Exception as e:
                print("Error in mail checking thread:", e)
            time.sleep(interval)
    threading.Thread(target=check_loop, daemon=True).start()

if __name__ == "__main__":
    periodic_check_and_notify(60)

schedule_reminders()  # Start reminders

def get_word_definition(word):
    url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        try:
            meanings = data[0].get('meanings', [])
            if meanings:
                definitions = meanings[0].get('definitions', [])
                if definitions:
                    return definitions[0].get('definition', 'No definition found.')
            return "No definition found."
        except (IndexError, KeyError):
            return "Error parsing definition."
    else:
        return f"Error: Word not found or API error (status code {response.status_code})."

def search():
    word = Entry.get().strip()
    if not word:
        messagebox.showinfo("Input error", "Please enter a word.")
        return
    definition = get_word_definition(word)
    Text.delete(1.0, "end")
    Text.insert("end", f"Definition of {word}:\n{definition}")

def get_volume_interface():
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(IAudioEndpointVolume._iid_, comtypes.CLSCTX_ALL, None)
    volume = comtypes.cast(interface, comtypes.POINTER(IAudioEndpointVolume))
    return volume

def increase_volume(step_db=5.0):
    volume = get_volume_interface()
    current_volume = volume.GetMasterVolumeLevel()
    max_volume = volume.GetVolumeRange()[1]
    new_volume = min(current_volume + step_db, max_volume)
    volume.SetMasterVolumeLevel(new_volume, None)

def decrease_volume(step_db=5.0):
    volume = get_volume_interface()
    current_volume = volume.GetMasterVolumeLevel()
    min_volume = volume.GetVolumeRange()[0]
    new_volume = max(current_volume - step_db, min_volume)
    volume.SetMasterVolumeLevel(new_volume, None)

def speak_and_display(text):
    text_to_speech.text_to_speech(text)
    #text_to_speech_display(text)
    print("Assistant:", text)  # Or update a label if you have a GUI text area

def text_to_speech_display(text):
    text_to_speech.text_to_speech(text)  # Call the function within the module
    Text.insert("end", "BOT<---" + text + "\n")
    Text.see("end")
   
image_y = 80
image_height = 200
y_center = image_y + image_height // 2

ButtonDecreaseVol = Button(root, text="V-", bg="#356696", pady=5, padx=15, borderwidth=3, relief=SOLID,
command=lambda: [decrease_volume(), text_to_speech_display("Volume decreased")])
ButtonDecreaseVol.place(x=15, y=500, width=45, height=110)

ButtonIncreaseVol = Button(root, text="V+", bg="#356696", pady=5, padx=15, borderwidth=3, relief=SOLID,
command=lambda: [increase_volume(), text_to_speech_display("Volume increased")])
ButtonIncreaseVol.place(x=610, y=495, width=45, height=110)

# frame
Frame= LabelFrame(root, padx=100, pady=7, borderwidth=3, relief="raised" )
Frame.config(bg="#6F8FAF")
Frame.grid(row=0, column=1, padx= 55, pady=10)

#text label
Text_label = Label(Frame, text="AI Assistant", font=("comic sans ms", 14, "bold"), bd=2, bg="#356696", fg="black")
Text_label.grid(row=0, column=0, padx=20, pady=10)

#image
image = ImageTk.PhotoImage(PilImage.open(r"C:\Users\moham\Desktop\VITRUAL ASSISTANT FOR DESKTOP USING PYTHON\AI Assistant Image.png"))

#image = ImageTk.PhotoImage(Image.open(r"C:\Users\moham\Desktop\VITRUAL ASSISTANT FOR DESKTOP USING PYTHON\AI Assistant Image.png"))
image_lables= Label(Frame, image=image)
image_lables.grid(row=1, column= 0, pady=20)

#Adding a text widget
Text= Text (root, font= ('courier 10 bold'),  bg= "#356696")
Text.grid (row=200, column= 200)
Text.place (x=80, y=465, width=515, height=100)

#entry widget
Entry= Entry(root, justify=CENTER)
Entry.place(x=80, y=570, width=515, height=50)

#button 1
Button1= Button(root, text="ASK", bg="#356696", pady= 16, padx= 40, borderwidth=3, relief=SOLID, command=ask)
Button1.place(x= 10, y= 700)

#button 2
Button2= Button(root, text="DELETE", bg="#356696", pady=16, padx=40, borderwidth=3, relief=SOLID, command=del_text )
Button2.place(x= 360, y= 700)

#button 3
Button3= Button(root, text="SEND", bg="#356696", pady= 16, padx= 40, borderwidth=3, relief=SOLID, command=send )
Button3.place(x= 130, y= 700)

#button 4
Button4= Button(root, text="TRANSLATE", bg="#356696", pady= 16, padx= 40, borderwidth=3, relief=SOLID, command=translate )
Button4.place(x= 500, y= 700)

#button 5
Button5= Button(root, text="STOP", bg="#356696", pady= 5, padx= 20, borderwidth=3, relief=SOLID, command=stop )
Button5.place(x= 265, y= 700)

#button 6
ButtonMail = Button(root, text= "SEND E-MAIL", bg="#356696", pady= 3, padx= 15, borderwidth= 4, relief= SOLID, command= send_mail_from_gui)
ButtonMail.place(x=250, y=635)  

#button 7
Button = Button(root, text= "SEARCH", bg="#356696", pady= 1, padx= 12, borderwidth= 3, relief= SOLID, command= search)
Button.place(x=265, y=740) 

#root.after(1000, lambda: text_to_speech.text_to_speech("Hello mam, I am your virtual assistant. what can I do for you today?"))
#root.mainloop()
root.after(1000, lambda: text_to_speech_display("Hello mam, I am your virtual assistant. what can I do for you today?"))

import traceback
if __name__ == "__main__":
    try:
        print("Program started. Close the window or press Ctrl+C to exit.")
        root.mainloop()
    except KeyboardInterrupt:
        print("Program interrupted by user. Exiting gracefully.")
    except Exception as e:
        print("Unhandled exception occurred:")
        traceback.print_exc()
        # Optional: keep window open or pause to read error
        input("Press Enter to exit...")
