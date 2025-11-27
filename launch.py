import webbrowser
import os
import urllib.parse

# --- FIX: LAUNCH_MAP is declared here, making it accessible to the function ---
LAUNCH_MAP = {
    # Websites
    "google": "https://google.com",
    "facebook": "https://facebook.com",
    "youtube": "https://youtube.com",
    "linkedin": "https://linkedin.com",
    "github": "https://github.com",
    "gmail": "https://mail.google.com",
    "reddit": "https://reddit.com",
    "twitter": "https://twitter.com",
    "instagram": "https://instagram.com",
    "stackoverflow": "https://stackoverflow.com",
    "netflix": "https://netflix.com",
    "amazon": "https://amazon.com",
    "wikipedia": "https://wikipedia.org",
    "discord": "https://discord.com",
    "quora": "https://quora.com",

    # Applications (Add your executables here)
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "paint": "mspaint.exe",
    "chrome": "chrome.exe",
    "vs code": "C:\\Program Files\\Microsoft VS Code\\Code.exe",
    "spotify": "C:\\Users\\User\\AppData\\Roaming\\Spotify\\Spotify.exe",
    "word": "C:\\Program Files\\Microsoft Office\\root\\Office16\\WINWORD.EXE",
    "excel": "C:\\Program Files\\Microsoft Office\\root\\Office16\\EXCEL.EXE",
    "powerpoint": "C:\\Program Files\\Microsoft Office\\root\\Office16\\POWERPNT.EXE",
    "cmd": "cmd.exe",
    "file explorer": "explorer.exe",
    "brave": "C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe",
    "settings": "ms-settings:",
    "thunderbird": "C:\\Program Files\\Mozilla Thunderbird\\thunderbird.exe",
    "mail": "C:\\Program Files\\Mozilla Thunderbird\\thunderbird.exe"
}
# -----------------------------------------------------------------------------

def handle_open_command(target, speak_func):
    """
    Handles commands starting with 'open'.
    If the target is not in the LAUNCH_MAP, it performs a Google search.
    """
    target = target.lower()

    if target in LAUNCH_MAP:
        # --- Logic for existing known links/apps ---
        path_or_url = LAUNCH_MAP[target]

        if path_or_url.startswith('http'):
            speak_func(f"Opening {target}")
            webbrowser.open(path_or_url)
        else:
            try:
                speak_func(f"Opening {target}")
                os.startfile(path_or_url)
            except FileNotFoundError:
                speak_func(f"Sorry, I couldn't find the application {target}.")
                return False
        return True

    else:
        # --- FALLBACK LOGIC: GOOGLE SEARCH ---

        speak_func(f"I couldn't find {target} in my direct list. Searching the web now.")

        search_query = urllib.parse.quote_plus(target)
        google_search_url = f"https://www.google.com/search?q={search_query}"

        webbrowser.open_new_tab(google_search_url)

        return True
