from rapidfuzz import process

known_commands = [
    "open calculator",
    "open google",
    "tell me a joke",
    "what is the weather",
    "what is your name",
    "make me laugh",
    "open resume",
    "open id proof",
    "hello",
    "search for",
    "student id card",
    "time now",
    "exit",
    "hai" 
]

def match_command(user_text):
    user_text = user_text.lower().strip()
    commands = [cmd.lower() for cmd in known_commands]
    match, score, idx = process.extractOne(user_text, commands)
    print(f"Matching '{user_text}': matched with '{match}' (score: {score})")
    if score > 70:
        return known_commands[idx]  # Return original casing from known_commands
    return None
