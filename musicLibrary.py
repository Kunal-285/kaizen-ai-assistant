import webbrowser
import urllib.parse
# Assume 'music' dictionary is available globally in musicLibrary.py

def handle_music_command(song_key, speak_func):
    """
    Handles music playback. Tries local library first, then falls back to YouTube search.
    """
    song_key = song_key.lower()

    # 1. Try to find the song in the local library
    if song_key in music:
        speak_func(f"Playing {song_key} from your library.")
        link = music[song_key]
        webbrowser.open(link)
        return True

    else:
        # 2. Fallback to YouTube Search
        speak_func(f"I couldn't find {song_key} in your library. Searching YouTube now.")

        # Safely encode the search query
        search_query = urllib.parse.quote_plus(f"{song_key} official music video")

        # Construct the YouTube search URL
        youtube_search_url = f"https://www.youtube.com/results?search_query={search_query}"

        webbrowser.open_new_tab(youtube_search_url)

        return True # The command was handled (by opening the search)



# musicLibrary.py
# Music library for KAI Voice Assistant 🎧

music = {
    # --- English / International Hits ---
    "starboy": "https://www.youtube.com/watch?v=34Na4j8AVgA",
    "starboy by the weeknd": "https://www.youtube.com/watch?v=34Na4j8AVgA",
    "blinding lights": "https://www.youtube.com/watch?v=fHI8X4OXluQ",
    "blinding lights by the weeknd": "https://www.youtube.com/watch?v=fHI8X4OXluQ",
    "shape of you": "https://www.youtube.com/watch?v=JGwWNGJdvx8",
    "shape of you by ed sheeran": "https://www.youtube.com/watch?v=JGwWNGJdvx8",
    "perfect": "https://www.youtube.com/watch?v=2Vv-BfVoq4g",
    "perfect by ed sheeran": "https://www.youtube.com/watch?v=2Vv-BfVoq4g",
    "under the influence": "https://www.youtube.com/watch?v=LPnDCTk8Npo",
    "under the influence by chris brown": "https://www.youtube.com/watch?v=LPnDCTk8Npo",
    "see you again": "https://www.youtube.com/watch?v=RgKAFK5djSk",
    "see you again by wiz khalifa": "https://www.youtube.com/watch?v=RgKAFK5djSk",
    "intentions": "https://www.youtube.com/watch?v=9p2wMpVVtXg",
    "intentions by justin bieber": "https://www.youtube.com/watch?v=9p2wMpVVtXg",
    "peaches": "https://www.youtube.com/watch?v=tQ0yjYUFKAE",
    "peaches by justin bieber": "https://www.youtube.com/watch?v=tQ0yjYUFKAE",
    "levitating": "https://www.youtube.com/watch?v=TUVcZfQe-Kw",
    "levitating by dua lipa": "https://www.youtube.com/watch?v=TUVcZfQe-Kw",
    "calm down": "https://www.youtube.com/watch?v=DsVxgOjNLbA",
    "calm down by rema": "https://www.youtube.com/watch?v=DsVxgOjNLbA",
    "love nwantiti": "https://www.youtube.com/watch?v=Fxuqx0AZMic",
    "love nwantiti by ckay": "https://www.youtube.com/watch?v=Fxuqx0AZMic",
    "mockingbird": "https://www.youtube.com/watch?v=S9bCLPwzSC0",
    "mockingbird by eminem": "https://www.youtube.com/watch?v=S9bCLPwzSC0",
    "not afraid": "https://www.youtube.com/watch?v=j5-yKhDd64s",
    "not afraid by eminem": "https://www.youtube.com/watch?v=j5-yKhDd64s",
    "without me": "https://www.youtube.com/watch?v=YVkUvmDQ3HY",
    "without me by eminem": "https://www.youtube.com/watch?v=YVkUvmDQ3HY",
    "in the end": "https://www.youtube.com/watch?v=eVTXPUF4Oz4",
    "in the end by linkin park": "https://www.youtube.com/watch?v=eVTXPUF4Oz4",
    "numb": "https://www.youtube.com/watch?v=kXYiU_JCYtU",
    "numb by linkin park": "https://www.youtube.com/watch?v=kXYiU_JCYtU",
    "industry baby": "https://www.youtube.com/watch?v=UTHLKHL_whs",
    "industry baby by lil nas x": "https://www.youtube.com/watch?v=UTHLKHL_whs",
    "goosebumps": "https://www.youtube.com/watch?v=_EyZUTDAH0U",
    "goosebumps by travis scott": "https://www.youtube.com/watch?v=_EyZUTDAH0U",
    "sunflower": "https://www.youtube.com/watch?v=ApXoWvfEYVU",
    "sunflower by post malone": "https://www.youtube.com/watch?v=ApXoWvfEYVU",
    "rockstar": "https://www.youtube.com/watch?v=UceaB4D0jpo",
    "rockstar by post malone": "https://www.youtube.com/watch?v=UceaB4D0jpo",
    "stay": "https://www.youtube.com/watch?v=kTJczUoc26U",
    "stay by kid laroi": "https://www.youtube.com/watch?v=kTJczUoc26U",
    "believer": "https://www.youtube.com/watch?v=7wtfhZwyrcc",
    "believer by imagine dragons": "https://www.youtube.com/watch?v=7wtfhZwyrcc",
    "thunder": "https://www.youtube.com/watch?v=fKopy74weus",
    "thunder by imagine dragons": "https://www.youtube.com/watch?v=fKopy74weus",
    "heat waves": "https://www.youtube.com/watch?v=mRD0-GxqHVo",
    "heat waves by glass animals": "https://www.youtube.com/watch?v=mRD0-GxqHVo",
    "bad habits": "https://www.youtube.com/watch?v=orJSJGHjBLI",
    "bad habits by ed sheeran": "https://www.youtube.com/watch?v=orJSJGHjBLI",
    "senorita": "https://www.youtube.com/watch?v=Pkh8UtuejGw",
    "senorita by shawn mendes": "https://www.youtube.com/watch?v=Pkh8UtuejGw",
    "attention": "https://www.youtube.com/watch?v=nfs8NYg7yQM",
    "attention by charlie puth": "https://www.youtube.com/watch?v=nfs8NYg7yQM",
    "we don't talk anymore": "https://www.youtube.com/watch?v=3AtDnEC4zak",
    "we don't talk anymore by charlie puth": "https://www.youtube.com/watch?v=3AtDnEC4zak",
    "unholy": "https://www.youtube.com/watch?v=Uq9gPaIzbe8",
    "unholy by sam smith": "https://www.youtube.com/watch?v=Uq9gPaIzbe8",

    # --- Hindi / Indian Songs ---
    "kesariya": "https://www.youtube.com/watch?v=BddP6PYo2gs",
    "kesariya by arijit singh": "https://www.youtube.com/watch?v=BddP6PYo2gs",
    "apna bana le": "https://www.youtube.com/watch?v=QYj2MDD0sdQ",
    "apna bana le by arijit singh": "https://www.youtube.com/watch?v=QYj2MDD0sdQ",
    "tum hi ho": "https://www.youtube.com/watch?v=Umqb9KENgmk",
    "tum hi ho by arijit singh": "https://www.youtube.com/watch?v=Umqb9KENgmk",
    "channa mereya": "https://www.youtube.com/watch?v=284Ov7ysmfA",
    "channa mereya by arijit singh": "https://www.youtube.com/watch?v=284Ov7ysmfA",
    "gerua": "https://www.youtube.com/watch?v=AEIVhBS6baE",
    "gerua by arijit singh": "https://www.youtube.com/watch?v=AEIVhBS6baE",
    "tera ban jaunga": "https://www.youtube.com/watch?v=KwjBWBxPblY",
    "tera ban jaunga by akhil sachdeva": "https://www.youtube.com/watch?v=KwjBWBxPblY",
    "raat bhar": "https://www.youtube.com/watch?v=4QH4cxqTq88",
    "raat bhar by arijit singh": "https://www.youtube.com/watch?v=4QH4cxqTq88",
    "tera hone laga hoon": "https://www.youtube.com/watch?v=koJlIGDImiU",
    "tera hone laga hoon by atif aslam": "https://www.youtube.com/watch?v=koJlIGDImiU",
    "jeena jeena": "https://www.youtube.com/watch?v=D0TPr8t0s6M",
    "jeena jeena by atif aslam": "https://www.youtube.com/watch?v=D0TPr8t0s6M",
    "dil diyan gallan": "https://www.youtube.com/watch?v=SAcpESN_Fk4",
    "dil diyan gallan by atif aslam": "https://www.youtube.com/watch?v=SAcpESN_Fk4",
    "tu hi hai": "https://www.youtube.com/watch?v=yDoouXj4elk",
    "tu hi hai by rahul mishra": "https://www.youtube.com/watch?v=yDoouXj4elk",
    "shiddat": "https://www.youtube.com/watch?v=f5A4zTJu8xk",
    "shiddat by manj musik": "https://www.youtube.com/watch?v=f5A4zTJu8xk",
    "pachtaoge": "https://www.youtube.com/watch?v=PQmrmVs10X8",
    "pachtaoge by arijit singh": "https://www.youtube.com/watch?v=PQmrmVs10X8",
    "o maahi": "https://www.youtube.com/watch?v=eKtbJZfGxrA",
    "o maahi by arijit singh": "https://www.youtube.com/watch?v=eKtbJZfGxrA",
    "heeriye": "https://www.youtube.com/watch?v=3A7jBjdYy1A",
    "heeriye by arijit singh": "https://www.youtube.com/watch?v=3A7jBjdYy1A",
    "tere vaaste": "https://www.youtube.com/watch?v=InF6ONzpO68",
    "tere vaaste by varun jain": "https://www.youtube.com/watch?v=InF6ONzpO68",
    "doobey": "https://www.youtube.com/watch?v=-E_2pBvmf2M",
    "doobey by lata mangeshkar": "https://www.youtube.com/watch?v=-E_2pBvmf2M",
    "maan meri jaan": "https://www.youtube.com/watch?v=Hrb8LMZnY6k",
    "maan meri jaan by king": "https://www.youtube.com/watch?v=Hrb8LMZnY6k",
    "tu aake dekhle": "https://www.youtube.com/watch?v=pE49WK-oNjU",
    "tu aake dekhle by king": "https://www.youtube.com/watch?v=pE49WK-oNjU",
    "illaahi": "https://www.youtube.com/watch?v=Ej9B4MpMySQ",
    "illaahi by arijit singh": "https://www.youtube.com/watch?v=Ej9B4MpMySQ",
    "gul": "https://www.youtube.com/watch?v=8zE6Gyg-PZc",
    "gul by anuv jain": "https://www.youtube.com/watch?v=8zE6Gyg-PZc",
    "husn": "https://www.youtube.com/watch?v=vvN0K7bJ_TQ",
    "husn by anuv jain": "https://www.youtube.com/watch?v=vvN0K7bJ_TQ",
    "alag aasman": "https://www.youtube.com/watch?v=5bA7nrdVEqg",
    "alag aasman by anuv jain": "https://www.youtube.com/watch?v=5bA7nrdVEqg",
    "baarishein": "https://www.youtube.com/watch?v=UzzCthKvJNM",
    "baarishein by anuv jain": "https://www.youtube.com/watch?v=UzzCthKvJNM",

    # --- Punjabi / Desi Hits ---
    "295": "https://youtu.be/n_FCrCQ6-bA",
    "295 by sidhu moosewala": "https://www.youtube.com/watch?v=8NJBz0OaV1o",
    "same beef": "https://www.youtube.com/watch?v=hC8CH0Z3L54",
    "same beef by sidhu moosewala": "https://www.youtube.com/watch?v=hC8CH0Z3L54",
    "so high": "https://www.youtube.com/watch?v=O1Ck7xqL0_A",
    "so high by sidhu moosewala": "https://www.youtube.com/watch?v=O1Ck7xqL0_A",
    "excuses": "https://www.youtube.com/watch?v=Rx0t9WzhM6A",
    "excuses by ap dhillon": "https://www.youtube.com/watch?v=Rx0t9WzhM6A",
    "brown munde": "https://www.youtube.com/watch?v=-h8grYbQETM",
    "brown munde by ap dhillon": "https://www.youtube.com/watch?v=-h8grYbQETM",
    "brown mundey by ap dhillon": "https://www.youtube.com/watch?v=-h8grYbQETM",
    "desires": "https://www.youtube.com/watch?v=kI9T9fak8nM",
    "desires by ap dhillon": "https://www.youtube.com/watch?v=kI9T9fak8nM",
    "insane": "https://www.youtube.com/watch?v=U4yFzkQpNKo",
    "insane by ap dhillon": "https://www.youtube.com/watch?v=U4yFzkQpNKo",
    "wo noh": "https://www.youtube.com/watch?v=wqN8XvYV3jE",
    "wo noh by shubh": "https://www.youtube.com/watch?v=wqN8XvYV3jE",
    "baller": "https://www.youtube.com/watch?v=3sPz9xVTGto",
    "baller by shubh": "https://www.youtube.com/watch?v=3sPz9xVTGto",
    "still rollin": "https://www.youtube.com/watch?v=3GwjfUFyY6M",
    "still rollin by shubh": "https://www.youtube.com/watch?v=3GwjfUFyY6M",

    # --- Meme / Fun Songs ---
    "rick roll": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
    "never gonna give you up": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
    "moye moye": "https://www.youtube.com/watch?v=bE4S0Qu86-I",
    "coffin dance": "https://www.youtube.com/watch?v=jNQXAC9IVRw",
    "sigma rule": "https://www.youtube.com/watch?v=HgzGwKwLmgM",
    "sigma rule song": "https://www.youtube.com/watch?v=HgzGwKwLmgM"
}


# Optional: Add categories for future "play something chill" feature
categories = {
    "party": ["levitating", "industry baby", "brown munde", "insane"],
    "chill": ["heat waves", "gul", "baarishein", "alag aasman"],
    "workout": ["believer", "not afraid", "rockstar", "thunder"],
    "romantic": ["perfect", "kesariya", "tere vaaste", "dil diyan gallan"],
    "sad": ["tum hi ho", "pachtaoge", "see you again", "numb"]
}
