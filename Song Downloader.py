import yt_dlp
import spotipy
import json, os
from spotipy.oauth2 import SpotifyClientCredentials

music_path = os.path.join(os.environ["USERPROFILE"], "Music")
with open("config.json", "r") as f:
    config = json.load(f)

sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id=config["Client_ID"],
    client_secret=config["Client_SECRET"]
))

def linkToMp3(link: str, platform: str):
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(music_path, "%(title)s.%(ext)s"),
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "256",
        }]
    }

    if platform == "youtube":
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.extract_info(link, download=True)
    else:
        track = sp.track(link)
        query = f"{track["artists"][0]["name"]} - {track["name"]}"
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([f"ytsearch1:{query}"])

def compareLink(link: str):
    if "open.spotify.com" in link:
        return "spotify"
    elif "www.youtube.com" or "www.youtu.be" in link:
        return "youtube"
    
def main():
    link = input("Enter music link: ")
    platform = compareLink(link)
    linkToMp3(link, platform)

if __name__ == "__main__":
    main()