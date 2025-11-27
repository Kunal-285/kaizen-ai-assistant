# KAIZEN Voice Assistant 🎤🤖

A Python-based voice assistant inspired by Alexa and Google Assistant, powered by Google's Gemini AI. KAIZEN can perform various tasks through voice commands including opening applications, playing music, fetching news, taking notes, and engaging in natural conversations.

## ✨ Features

- **🎯 Voice Activation**: Wake word detection using "Kaizen"
- **🧠 AI-Powered Responses**: Integrated with Google Gemini 2.5 Flash for intelligent conversations
- **🚀 Application Control**: Open websites and applications via voice commands
- **🎵 Music Playback**: Play songs from your custom music library
- **📰 News Updates**: Fetch top 3 headlines from India (NewsAPI)
- **📝 Note Taking**: Save and retrieve voice notes persistently
- **⏰ Time & Date**: Get current time information
- **📖 Dictionary**: Get AI-powered word definitions
- **🔍 Web Search**: Quick AI summaries on any topic
- **🔊 Natural TTS**: Text-to-speech using Google Text-to-Speech (gTTS) with Pygame

## 🛠️ Technologies Used

- **Speech Recognition**: Google Speech Recognition API via `speech_recognition`
- **AI Engine**: Google Gemini 2.5 Flash
- **Text-to-Speech**: gTTS (Google Text-to-Speech)
- **Audio Playback**: Pygame mixer
- **News API**: NewsAPI for real-time headlines
- **Environment Management**: python-dotenv

## 📋 Prerequisites

- Python 3.8 or higher
- Working microphone for voice input
- Active internet connection
- Required API Keys:
  - **Google Gemini API Key** ([Get it here](https://aistudio.google.com/app/apikey))
  - **NewsAPI Key** ([Get it here](https://newsapi.org/))

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/Kunal-285/kaizen-ai-assistant.git
cd kaizen-ai-assistant
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

**For PyAudio installation issues:**
- **Windows**: `pip install pipwin && pipwin install pyaudio`
- **macOS**: `brew install portaudio && pip install pyaudio`
- **Linux**: `sudo apt-get install python3-pyaudio`

### 3. Set Up Environment Variables

Create a `.env` file in the project root:
```env
GEMINI_API_KEY=your_gemini_api_key_here
NEWSAPI_KEY=your_newsapi_key_here
```

### 4. Create Supporting Modules

Create these three Python files in your project directory:

**`musicLibrary.py`**
```python
# Music library with song links
music = {
    "song1": "https://www.youtube.com/watch?v=...",
    "song2": "https://www.youtube.com/watch?v=...",
    # Add your favorite songs
}

def handle_music_command(song_key, speak_func):
    """Handles music playback commands"""
    if song_key in music:
        speak_func(f"Playing {song_key}")
        # Add your music playing logic here
        return True
    else:
        speak_func(f"Sorry, I couldn't find {song_key} in your music library.")
        return False
```

**`launch.py`**
```python
import webbrowser

# Application/Website mappings
SITES = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "github": "https://www.github.com",
    # Add more sites
}

def handle_open_command(target, speak_func):
    """Handles opening websites and applications"""
    target = target.lower().strip()

    for key, url in SITES.items():
        if key in target:
            speak_func(f"Opening {key}")
            webbrowser.open(url)
            return True

    speak_func(f"Sorry, I don't know how to open {target}")
    return False
```

**`note_handler.py`**
```python
import json
import os
from datetime import datetime

NOTES_FILE = "notes.json"

def save_note(note, speak_func):
    """Save a note with timestamp"""
    try:
        # Load existing notes
        if os.path.exists(NOTES_FILE):
            with open(NOTES_FILE, 'r') as f:
                notes = json.load(f)
        else:
            notes = []

        # Add new note
        notes.append({
            "note": note,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

        # Save back to file
        with open(NOTES_FILE, 'w') as f:
            json.dump(notes, f, indent=2)

        speak_func("Note saved successfully!")
    except Exception as e:
        speak_func(f"Error saving note: {e}")

def read_notes(speak_func):
    """Read all saved notes"""
    try:
        if not os.path.exists(NOTES_FILE):
            speak_func("You haven't saved any notes yet.")
            return

        with open(NOTES_FILE, 'r') as f:
            notes = json.load(f)

        if not notes:
            speak_func("You have no saved notes.")
            return

        speak_func(f"You have {len(notes)} saved notes.")
        for i, entry in enumerate(notes, 1):
            speak_func(f"Note {i}: {entry['note']}")
    except Exception as e:
        speak_func(f"Error reading notes: {e}")
```

## 📦 Requirements

**`requirements.txt`**
```
SpeechRecognition==3.10.0
gTTS==2.5.0
pygame==2.5.2
requests==2.31.0
google-genai==0.3.0
python-dotenv==1.0.0
PyAudio==0.2.14
```

## 🎯 Usage

### Starting the Assistant
```bash
python main.py
```

### Basic Workflow
1. **Wait for initialization**: "Initializing KAIZEN...."
2. **Say the wake word**: "Kaizen"
3. **Wait for acknowledgment**: Random response (e.g., "Yes sir", "I'm listening")
4. **Give your command**: Speak clearly
5. **Get response**: KAIZEN will execute and respond

### Example Session
```
User: "Kaizen"
KAIZEN: "Yes sir"
User: "What time is it?"
KAIZEN: "The current time is 3:45 PM"

User: "Kaizen"
KAIZEN: "Online. What do you need?"
User: "Play song1"
KAIZEN: "Playing song1"
```

## 📝 Voice Commands Reference

| Category | Command | Action |
|----------|---------|--------|
| **Control** | `shutdown` / `bye` | Exit KAIZEN |
| **Web/Apps** | `open [website/app]` | Opens specified site/app |
| **Music** | `play [song name]` | Plays song from library |
| **Time** | `what time is it` | Tells current time |
| | `tell me the time` | Tells current time |
| **News** | `news` | Top 3 India headlines |
| **Notes** | `remember [text]` | Saves a note |
| | `save this [text]` | Saves a note |
| | `read my notes` | Reads all notes |
| | `what did i save` | Reads all notes |
| **AI Features** | `define [word]` | Word definition |
| | `search for [topic]` | 2-sentence summary |
| | Any other text | General AI chat |

## 🗂️ Project Structure

```
kaizen-voice-assistant/
│
├── main.py              # Main assistant logic & entry point
├── musicLibrary.py      # Music library & playback handler
├── launch.py            # Website/app launcher
├── note_handler.py      # Note saving & retrieval
│
├── .env                 # Environment variables (create this)
├── notes.json           # Saved notes (auto-generated)
├── temp.mp3             # Temporary TTS file (auto-generated)
│
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── .gitignore          # Git ignore file
```

## 🔧 Configuration

### Customize Wake Word Responses
Edit `KAIZEN_RESPONSES` in `main.py`:
```python
KAIZEN_RESPONSES = [
    "Yes sir",
    "I'm listening.",
    "Hey there!",
    # Add your custom responses
]
```

### Add Music to Library
Edit `musicLibrary.py`:
```python
music = {
    "despacito": "https://www.youtube.com/watch?v=kJQP7kiw5Fk",
    "shape of you": "https://www.youtube.com/watch?v=JGwWNGJdvx8",
    "your song": "your_link_here"
}
```

### Add Websites/Apps
Edit `launch.py`:
```python
SITES = {
    "stackoverflow": "https://stackoverflow.com",
    "twitter": "https://twitter.com",
    "your site": "https://yoursite.com"
}
```

### Adjust Microphone Sensitivity
Modify in `main.py`:
```python
# For wake word detection
audio = r.listen(source, timeout=2, phrase_time_limit=1)

# For command detection
audio = r.listen(source, timeout=5, phrase_time_limit=5)
```

## 🐛 Troubleshooting

### Microphone Not Detected
```bash
# Test your microphone
python -m speech_recognition
```
- Ensure microphone permissions are enabled
- Check default input device in system settings
- Try different USB ports for external mics

### PyAudio Installation Fails
**Windows:**
```bash
pip install pipwin
pipwin install pyaudio
```

**Linux:**
```bash
sudo apt-get install portaudio19-dev python3-pyaudio
pip install pyaudio
```

**macOS:**
```bash
brew install portaudio
pip install pyaudio
```

### Speech Recognition Errors
- **"Could not understand audio"**: Speak more clearly, reduce background noise
- **Timeout errors**: Increase `timeout` value in `listen()` calls
- **Connection errors**: Check internet connection (Google Speech API requires internet)

### Gemini API Issues
- Verify API key in `.env` file
- Check quota at [Google AI Studio](https://aistudio.google.com/)
- Ensure API key has proper permissions
- Check for billing if using paid tier

### Audio Playback Problems
Install ffmpeg:
- **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html)
- **macOS**: `brew install ffmpeg`
- **Linux**: `sudo apt-get install ffmpeg`

### "Module not found" Errors
```bash
# Reinstall all dependencies
pip install -r requirements.txt --force-reinstall
```

## ⚡ Performance Tips

1. **Reduce TTS delay**: Use a faster TTS service or cache common responses
2. **Improve recognition**: Adjust `energy_threshold` for your environment
3. **Speed up AI**: Use shorter system prompts in `aiProcess()`
4. **Network optimization**: Cache news for 5-10 minutes

## 🔒 Security Notes

- **Never commit `.env` file** to version control
- Keep API keys secure and rotate them periodically
- Add `.env` to your `.gitignore`:
```
.env
temp.mp3
notes.json
__pycache__/
*.pyc
```

## 🤝 Contributing

Contributions are welcome! Here's how:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/AmazingFeature`
3. Commit changes: `git commit -m 'Add AmazingFeature'`
4. Push to branch: `git push origin feature/AmazingFeature`
5. Open a Pull Request

### Ideas for Contribution
- Add more voice commands
- Improve error handling
- Add local wake word detection (offline)
- Integrate with smart home devices
- Add multi-language support
- Create GUI interface

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Developer

**Developed by Kunal [Klab]**

A personal AI assistant project focused on voice interaction and AI integration.

## 🙏 Acknowledgments

- [Google Speech Recognition API](https://cloud.google.com/speech-to-text)
- [Google Gemini AI](https://deepmind.google/technologies/gemini/)
- [NewsAPI](https://newsapi.org/)
- [gTTS - Google Text-to-Speech](https://github.com/pndurette/gTTS)
- [Speech Recognition Library](https://github.com/Uberi/speech_recognition)
- [Pygame](https://www.pygame.org/)

## 📞 Support & Contact

- **Issues**: Open an issue on [GitHub Issues](https://github.com/Kunal-285/kaizen-ai-assistant/issues)
- **Discussions**: Use [GitHub Discussions](https://github.com/Kunal-285/kaizen-ai-assistant/discussions)
- **Email**: kv413437@gmail.com

## 🚀 Future Enhancements

- [ ] Offline wake word detection
- [ ] Multi-language support
- [ ] GUI interface with PyQt/Tkinter
- [ ] Calendar integration
- [ ] Email management
- [ ] Weather updates
- [ ] Reminder system
- [ ] Smart home control
- [ ] Custom voice profiles
- [ ] Conversation history

---

**⚠️ Note**: This assistant requires API keys and internet connectivity. Keep your credentials secure and monitor your API usage to avoid unexpected charges.

**Made with ❤️ by Klab**
