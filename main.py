from bs4 import BeautifulSoup
import requests
import spotipy
from spotipy.oauth2 import SpotifyOAuth


CLIENT_SECRET = "9fd9f93b5cbf4233beaaa81dddf50ae0"
# "d48cb49d3b554e5384160a21d442f17b"
CLIENT_ID = "bb8200c13a4a45ecb8808b770cc6bc2a"
#57060b5eb9034b0eaffeef1da4fc3e32"

date = input("which year do you want ot travel to? Type the date in this format YYYY-MM-DD: ")
response = requests.get("https://www.billboard.com/chart/hot-100/"+date)

soup = BeautifulSoup(response.text,"html.parser")
song_names_spans = soup.select("li ul li h3")
song_name = [song.getText().strip() for song in song_names_spans]
song_names = ["The list of song", "titles from your", "web scrape"]

sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
         scope="playlist-modify-private",
         redirect_uri="https://open.spotify.com/",
         client_id=CLIENT_ID,
         client_secret=CLIENT_SECRET,
         show_dialog=True,
         cache_path="token.text,",
         username="31csbs2ozqg757ikufy3fnefkyii"
)
)

user_id = sp.current_user()["id"]
print(user_id)

song_uris = []
year = date.split("-")[0]

for song in song_names:
    result = sp.search(q=f"track:{song} year:{year}", type="track")
    print(result)
    try:
       uri = result["tracks"]["items"][0]["uri"]
       song_uris.append(uri)
    except IndexError:
       print(f"{song} doesn't exist in Spotify. Skipped.")


playlist = sp.user_playlist_create(user=user_id,name=f"{date} billboard 100 songs",public=False)
print(playlist)

sp.playlist_add_items(playlist_id=playlist["id"],items=song_uris)

