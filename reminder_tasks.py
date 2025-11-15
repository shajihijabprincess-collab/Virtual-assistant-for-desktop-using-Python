import pyttsx3
from apscheduler.schedulers.background import BackgroundScheduler

def text_to_speech(text):
    engine = pyttsx3.init()
    rate = engine.getProperty('rate')
    engine.setProperty('rate', rate - 70)
    engine.say(text)
    engine.runAndWait()

say_text = text_to_speech  # alias

scheduler = BackgroundScheduler()
scheduler.start()

def remind_drink_water():
    message = "Reminder: Mam, Time to drink water!"
    print(message)
    say_text(message)

def remind_walk():
    message = "Reminder: Mam, Time to take a walk!"
    print(message)
    say_text(message)

def schedule_reminders():
    if scheduler.get_job('drink_water'):
        scheduler.remove_job('drink_water')
    scheduler.add_job(remind_drink_water, 'interval', minutes=6, id='drink_water')

    if scheduler.get_job('walk'):
        scheduler.remove_job('walk')
    scheduler.add_job(remind_walk, 'interval', minutes=6, id='walk')

schedule_reminders()
