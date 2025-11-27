import os
import random # Added import for random selection

NOTE_FILE = "kaizen_notes.txt"

# List of responses for variety when a note is successfully saved
SAVE_CONFIRMATIONS = [
    "Got it. Note secured.",
    "Acknowledged. I've written that down.",
    "Note saved successfully.",
    "Consider it done. I'll remember that.",
    "Affirmative. I've logged your entry.",
]

def save_note(text, speak_func):
    """Saves a new text note to the file."""
    try:
        # Open the file in append mode ('a') to add the new note
        with open(NOTE_FILE, "a") as f:
            f.write(text + "\n")

        # Randomly choose and speak a confirmation response
        confirmation = random.choice(SAVE_CONFIRMATIONS)
        speak_func(confirmation)

    except Exception:
        speak_func("Sorry, I ran into an error trying to save your note.")

def read_notes(speak_func):
    """Reads all existing notes and speaks the last 3."""
    try:
        if not os.path.exists(NOTE_FILE):
            speak_func("I have no notes saved yet.")
            return

        with open(NOTE_FILE, "r") as f:
            # Read all lines, filter out any empty lines, and get the last 3
            all_notes = [line.strip() for line in f.readlines() if line.strip()]

            if not all_notes:
                speak_func("The note file is empty.")
                return

            last_notes = all_notes[-3:] # Get the last three notes

            if len(all_notes) > 3:
                speak_func(f"You have {len(all_notes)} notes saved. Here are the last few:")
            else:
                speak_func("Here are all of your saved notes:")

            # Speak each note individually
            for i, note in enumerate(last_notes):
                speak_func(f"Note number {len(all_notes) - len(last_notes) + i + 1}: {note}")

    except Exception:
        speak_func("I had trouble accessing your saved notes.")
