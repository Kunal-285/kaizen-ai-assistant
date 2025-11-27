#import necessary libraries
import speech_recognition as sr
import webbrowser
import datetime
import musicLibrary
import requests
from google import genai
from gtts import gTTS
import pygame
import os
import datetime
import random
from dotenv import load_dotenv
from launch import handle_open_command
from note_handler import save_note, read_notes

# Load environment variables from .env file
load_dotenv()

# Initialize global instances
recognizer = sr.Recognizer()

# Set properties for the TTS engine
newsapi = os.getenv("NEWSAPI_KEY")
# Fetch Gemini API key from environment variables
gemini_api_key = os.getenv("GEMINI_API_KEY")

# Predefined responses for Kaizen wake word acknowledgment
KAIZEN_RESPONSES = [
    "Yes sir ",
    "I'm listening.",
    "Hey there! ?",
    "What's on your mind?",
    "Yeah.",
    "Kaizen active. What's the next step?",
    "Online. What do you need?",
    "Hello! How can I improve your day?",

]

# Text-to-Speech function using gTTS and Pygame

def speak(text):
    """Converts text to speech using gTTS and plays the audio using Pygame."""
    try:
        tts = gTTS(text, lang='en')
        tts.save("temp.mp3")

        # Initialize Pygame mixer
        pygame.mixer.init()

        # Load and play the MP3 file
        pygame.mixer.music.load("temp.mp3")
        pygame.mixer.music.play()

        # Wait until the music stops playing
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

        # Clean up
        pygame.mixer.music.unload()
        os.remove("temp.mp3")
    except Exception as e:
        # Fallback print if TTS or Pygame fails
        print(f"TTS Error: {e} - Falling back to text output.")
        print(f"Kaizen: {text}")

# AI Processing function using Gemini API

def aiProcess(command):
    """Processes general commands using the Gemini API."""
    try:
        # Initialize the Gemini client using the globally fetched key
        client = genai.Client(api_key=gemini_api_key)

        # Define the system prompt for the AI
        system_prompt = "You are a virtual assistant named Kaizen skilled in general tasks like Alexa and Google Cloud developed by Klab. Give short responses please."

        # Call the Gemini API with the combined system prompt and user command
        response = client.models.generate_content(
            model='gemini-2.5-flash',  # Fast and affordable model for chat
            contents=[
                system_prompt,
                f"User command: {command}"
            ]
        )

        # Return the generated text
        return response.text

    except Exception as e:
        print(f"Gemini API Error: {e}")
        # Return a fallback message for the user to hear
        return "Sorry, I couldn't connect to my AI brain. Please check your API key and quota."


# Command processing function
def processCommand(c):
    """Decides which specific action to take based on the transcribed command."""
    c_lower = c.lower()

    # --- 1. OPEN APPS/WEBSITES ---
    if c_lower.startswith("open"):
        # Error check: ensure there's a target word
        if len(c_lower.split()) < 2:
            speak("What would you like me to open?")
            return

        # Safely extract the target name (e.g., 'w3 school website')
        target = c_lower.split(" ", 1)[1].strip()

        # Call the external handler from launch.py
        if handle_open_command(target, speak):
            return

    # --- 2. PLAY MUSIC ---
    elif c_lower.startswith("play"):
        # Error check: ensure there's a song name
        if len(c_lower.split()) < 2:
            speak("What song would you like me to play?")
            return

        song_key = " ".join(c_lower.split(" ")[1:])

        # Call the external handler from musicLibrary.py
        if musicLibrary.handle_music_command(song_key, speak):
            return

    # --- 3. SAVE A NOTE ---
    elif c_lower.startswith("remember") or c_lower.startswith("save this"):
        # Extract everything after the first one or two words ("remember", "save this")
        if "remember" in c_lower:
            note = c_lower.split("remember", 1)[1].strip()
        elif "save this" in c_lower:
            note = c_lower.split("save this", 1)[1].strip()
        else:
            note = "" # Should not happen based on elif check

        if note:
            save_note(note, speak)
        else:
            speak("What exactly should I remember for you?")
        return

    # --- 4. READ NOTES ---
    elif "read my notes" in c_lower or "what did i save" in c_lower:
        read_notes(speak)
        return

    # --- 5. TIME AND DATE ---
    elif "what time is it" in c_lower or "tell me the time" in c_lower:
        now = datetime.datetime.now()
        current_time = now.strftime("%I:%M %p")
        speak(f"The current time is {current_time}")
        return

    # --- 6. DICTIONARY DEFINITION (AI FUNCTION) ---
    elif c_lower.startswith("define"):
        word = c_lower.split(" ", 1)[1].strip()
        if word:
            ai_query = f"Provide a brief, single-sentence definition for the word: {word}"
            output = aiProcess(ai_query)
            speak(output)
        else:
            speak("Please tell me which word you would like me to define.")
        return

    # --- 7. SEARCH/WIKIPEDIA SUMMARY (AI FUNCTION) ---
    elif c_lower.startswith("search for"):
        topic = c_lower.split(" ", 2)[2].strip()
        if topic:
            ai_query = f"Provide a two-sentence summary of the topic: {topic}"
            output = aiProcess(ai_query)
            speak(output)
        else:
            speak("Please tell me what topic you would like me to search for.")
        return

    # --- 8. NEWS (Custom API call) ---
    elif "news" in c_lower:
        r = requests.get(
            f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}"
        )
        if r.status_code == 200:
            data = r.json()
            articles = data.get("articles", [])

            speak("Here are the top headlines for India:")
            for article in articles[:3]: # Read top 3 articles for brevity
                speak(article["title"])
        else:
            speak("Sorry, I could not fetch the news headlines.")

    # --- 9. GENERAL CHAT (Fallback to Gemini) ---
    else:
        output = aiProcess(c)
        speak(output)


if __name__ == "__main__":

    speak("Initializing KAIZEN....")
    while True:
        r = sr.Recognizer()

        print("recognizing...")
        try:
            with sr.Microphone() as source:
                #wake word detection loop
                print("Listening for wake word 'Kaizen'...")
                # Short timeout/phrase limit to quickly reset if no wake word is heard
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word = r.recognize_google(audio)

            # CHECK FOR KAIZEN WAKE WORD
            if word.lower() == "kaizen":
                #  ACKNOWLEDGMENT MESSAGE
                acknowledgement = random.choice(KAIZEN_RESPONSES)
                speak(acknowledgement)

                # Listen for the command
                with sr.Microphone() as source:
                    print("Kaizen Active... listening for command.")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    print(f"Command heard: {command}")

                    # --- EXIT LOGIC ---
                    if "shutdown" in command.lower() or "bye" in command.lower():
                        # UPDATED SHUTDOWN MESSAGE
                        speak("Goodbye! Shutting down Kaizen.")
                        break
                    # ------------------

                    processCommand(command)

        except sr.UnknownValueError:
            # This is the most common error when no speech is detected, safe to ignore
            pass
        except Exception as e:
            # Handle other recognition errors gracefully
            print(f"Error during recognition: {e}")
