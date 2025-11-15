import pyttsx3
import queue
import threading
import atexit

engine = pyttsx3.init()
rate = engine.getProperty('rate')
engine.setProperty('rate', rate - 70)

speech_queue = queue.Queue()
stop_signal = object()  # Sentinel value to tell the worker to stop

def speech_worker():
    while True:
        text = speech_queue.get()
        if text is stop_signal:
            break
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print("Speech error:", e)
        speech_queue.task_done()

worker_thread = threading.Thread(target=speech_worker, daemon=True)
worker_thread.start()

def text_to_speech(text):
    speech_queue.put(text)

# Clean up the speech engine and thread on exit
def cleanup():
    try:
        speech_queue.put(stop_signal)
        worker_thread.join()
        engine.stop()
    except Exception as e:
        print("Cleanup error:", e)

atexit.register(cleanup)
