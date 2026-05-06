import os
import urllib.request

base_url = "https://www.lookingatsomething.com/"

files = [
    "html/sounds/rain.ogg",
    "html/sounds/rain.mp3",
    "html/sounds/birds.ogg",
    "html/sounds/birds.mp3",
    "html/sounds/thunder.ogg",
    "html/sounds/thunder.mp3"
]

def download_file(url_path):
    url = base_url + url_path
    local_path = url_path
    dir_name = os.path.dirname(local_path)
    if dir_name:
        os.makedirs(dir_name, exist_ok=True)
    
    try:
        print(f"Downloading {url} to {local_path}")
        urllib.request.urlretrieve(url, local_path)
    except Exception as e:
        print(f"Failed to download {url}: {e}")

for f in files:
    download_file(f)
