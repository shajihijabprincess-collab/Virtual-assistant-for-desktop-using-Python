import pyttsx3
import threading
import pythoncom
import queue
import atexit

speech_queue = queue.Queue()
stop_signal = object()  # sentinel to stop speech worker thread

def speech_worker():
    pythoncom.CoInitialize()
    try:
        engine = pyttsx3.init()  # Create engine inside the worker thread
        rate = engine.getProperty('rate')
        engine.setProperty('rate', rate - 70)
        while True:
            item = speech_queue.get()
            if item is stop_signal:
                break
            engine.say(item)
            engine.runAndWait()
            speech_queue.task_done()
        engine.stop()
    finally:
        pythoncom.CoUninitialize()

worker_thread = threading.Thread(target=speech_worker, daemon=True)
worker_thread.start()

def queued_text_to_speech(text):
    speech_queue.put(text)

# Cleanup function to gracefully shutdown on program exit
def cleanup():
    speech_queue.put(stop_signal)
    worker_thread.join()

atexit.register(cleanup)

if __name__ == "__main__":
    queued_text_to_speech("  ")  # This should now produce speech