import os
from PIL import Image

DEFAULT_FILE = r"C:\Users\moham\Desktop\VITRUAL ASSISTANT FOR DESKTOP USING PYTHON\AI assistant.txt"
new_file = r"C:\Users\moham\Desktop\VITRUAL ASSISTANT FOR DESKTOP USING PYTHON\s1.txt"

def create_file(filename=new_file):
    try:
        with open(filename, "w") as f:  # Use "w" to create or overwrite safely
            pass
        return f"File '{filename}' created."
    except Exception as e:
        return str(e)

def read_file(filename):
    try:
        with open(filename, "r") as file:
            return file.read()
    except FileNotFoundError:
        return "File not found."
    except Exception as e:
        return str(e)

def write_file(text, filename):
    try:
        with open(filename, "w") as file:
            file.write(text)
        return f"File '{os.path.basename(filename)}' written successfully."
    except Exception as e:
        return str(e)
    

def append_file(text, filename):
    try:
        with open(filename, "a") as file:
            file.write(text)
        return f"File '{os.path.basename(filename)}' appended successfully."
    except Exception as e:
        return str(e) 
    
import os 

def open_file(filepath):
    try:
        print(f"DEBUG: Trying to open file: {filepath}")
        if not os.path.exists(filepath):
            return f"File {filepath} does not exist."
        os.startfile(filepath)
        return f"Opened file {os.path.basename(filepath)}."
    except Exception as e:
        return f"Error opening file: {str(e)}"
    
import os

def delete_file(filename):
    print(f"Attempting to delete file: {filename}")  # Debug print

    if not os.path.isfile(filename):
        print(f"File does not exist: {filename}")
        return f"File '{filename}' not found."

    try:
        os.remove(filename)
        print(f"File deleted: {filename}")
        return f"File '{filename}' deleted."
    except PermissionError:
        print("Permission denied error.")
        return "Permission denied. Please close any program using this file and try again."
    except Exception as e:
        print(f"Error deleting file: {e}")
        return f"Error deleting file: {str(e)}"
    
from PIL import Image

def image_doc(image_path):
    try:
        img = Image.open(image_path)
        img.show()
        return "Image opened successfully."
    except Exception as e:
        return f"Failed to open image: {str(e)}"

